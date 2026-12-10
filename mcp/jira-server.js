#!/usr/bin/env node

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const EXCLUDE_LABELS = new Set(["internal-only"]);
const BAD_RESOLUTIONS = new Set(["Duplicate", "Won't Do", "Cannot Reproduce"]);
const TYPE_MAP = {
  Story: "new_features",
  "New Feature": "new_features",
  Improvement: "improvements",
  Bug: "fixed_issues",
};

function requiredEnv(name) {
  const value = process.env[name];
  if (!value) throw new Error(`${name} is required`);
  return value;
}

function jiraHeaders() {
  const email = requiredEnv("ATLASSIAN_EMAIL");
  const token = requiredEnv("ATLASSIAN_API_TOKEN");
  return {
    Accept: "application/json",
    "Content-Type": "application/json",
    Authorization: `Basic ${Buffer.from(`${email}:${token}`).toString("base64")}`,
  };
}

async function jiraRequest(method, path, params) {
  const baseUrl = requiredEnv("ATLASSIAN_BASE_URL").replace(/\/$/, "");
  const url = new URL(`${baseUrl}${path}`);
  for (const [key, value] of Object.entries(params || {})) {
    if (value !== undefined && value !== null) url.searchParams.set(key, String(value));
  }

  const response = await fetch(url, { method, headers: jiraHeaders() });
  const text = await response.text();
  if (!response.ok) {
    throw new Error(`Jira request failed (${response.status}): ${text}`);
  }
  return text ? JSON.parse(text) : {};
}

function adfText(value) {
  if (typeof value === "string") return value;
  if (!value) return "";
  if (typeof value.text === "string") return value.text;
  if (Array.isArray(value)) return value.map(adfText).filter(Boolean).join("\n");
  if (Array.isArray(value.content)) return value.content.map(adfText).filter(Boolean).join("\n");
  return "";
}

function normalizeIssue(issue) {
  const fields = issue.fields || {};
  const key = issue.key;
  const baseUrl = requiredEnv("ATLASSIAN_BASE_URL").replace(/\/$/, "");
  return {
    key,
    summary: fields.summary,
    description: adfText(fields.description),
    status: fields.status?.name,
    resolution: fields.resolution?.name,
    issue_type: fields.issuetype?.name,
    priority: fields.priority?.name,
    labels: fields.labels || [],
    components: (fields.components || []).map((item) => item.name).filter(Boolean),
    fix_versions: (fields.fixVersions || []).map((item) => item.name).filter(Boolean),
    release_note: adfText(fields.customfield_10100),
    url: `${baseUrl}/browse/${key}`,
  };
}

export function classifyIssue(fields) {
  const labels = new Set(fields.labels || []);
  const status = fields.status;
  const resolution = fields.resolution;
  if ([...labels].some((label) => EXCLUDE_LABELS.has(label))) {
    return [null, "internal-only label"];
  }
  if (BAD_RESOLUTIONS.has(resolution)) {
    return [null, `resolution is ${resolution}`];
  }
  if (labels.has("known-issue")) return ["known_issues", null];
  if (status !== "Done") return [null, `status is ${status}, not Done (unreleased)`];
  if (labels.has("breaking-change") || labels.has("deprecation")) {
    return ["upgrade_notes", null];
  }
  const category = TYPE_MAP[fields.issue_type];
  if (!category) return [null, `issue type ${fields.issue_type} is not customer-facing`];
  return [category, null];
}

const server = new McpServer({
  name: "Atlassian Jira Release Notes",
  version: "1.0.0",
});

const issueFields =
  "summary,description,status,resolution,issuetype,priority,labels,components,fixVersions,customfield_10100";

server.tool(
  "search_issues",
  "Search Jira with JQL and return normalized issue summaries.",
  {
    jql: z.string().min(1),
    max_results: z.number().int().min(1).max(100).optional().default(50),
  },
  async ({ jql, max_results }) => {
    const data = await jiraRequest("GET", "/rest/api/3/search/jql", {
      jql,
      maxResults: max_results,
      fields: issueFields,
    });
    const issues = (data.issues || []).map(normalizeIssue);
    return { content: [{ type: "text", text: JSON.stringify({ total: data.total ?? issues.length, issues }, null, 2) }] };
  },
);

server.tool(
  "get_issue",
  "Get the details for one Jira issue key.",
  { issue_key: z.string().min(1) },
  async ({ issue_key }) => {
    const data = await jiraRequest("GET", `/rest/api/3/issue/${encodeURIComponent(issue_key)}`, {
      fields: issueFields,
    });
    return { content: [{ type: "text", text: JSON.stringify(normalizeIssue(data), null, 2) }] };
  },
);

server.tool(
  "list_fix_versions",
  "List Jira project versions.",
  { project_key: z.string().optional() },
  async ({ project_key }) => {
    const project = project_key || process.env.ATLASSIAN_PROJECT_KEY || "CP";
    const data = await jiraRequest("GET", `/rest/api/3/project/${encodeURIComponent(project)}/versions`);
    const versions = data.map((version) => ({
      id: version.id,
      name: version.name,
      description: version.description,
      released: version.released ?? false,
      release_date: version.releaseDate,
    }));
    return { content: [{ type: "text", text: JSON.stringify({ project, versions }, null, 2) }] };
  },
);

server.tool(
  "normalize_for_release_notes",
  "Search Jira and apply the repository's release-note inclusion, exclusion, and flag rules.",
  {
    jql: z.string().optional(),
    project_key: z.string().optional(),
    version_name: z.string().optional(),
  },
  async ({ jql, project_key, version_name }) => {
    const project = project_key || process.env.ATLASSIAN_PROJECT_KEY || "CP";
    let query = jql;
    if (!query) {
      query = `project = "${project}"`;
      if (version_name) query += ` AND fixVersion = "${version_name}"`;
    }
    const data = await jiraRequest("GET", "/rest/api/3/search/jql", {
      jql: query,
      maxResults: 100,
      fields: issueFields,
    });

    const included = [];
    const excluded = [];
    const flags = [];
    for (const issue of data.issues || []) {
      const normalized = normalizeIssue(issue);
      const [category, reason] = classifyIssue({
        labels: normalized.labels,
        status: normalized.status,
        resolution: normalized.resolution,
        issue_type: normalized.issue_type,
      });
      if (reason) {
        excluded.push({ key: normalized.key, summary: normalized.summary, reason });
        continue;
      }
      included.push({
        key: normalized.key,
        category,
        type: normalized.issue_type,
        priority: normalized.priority,
        components: normalized.components,
        summary: normalized.summary,
        description: normalized.description,
        release_note_field: normalized.release_note || null,
      });
      if (!normalized.release_note && normalized.description.split(/\s+/).filter(Boolean).length < 8) {
        flags.push({
          key: normalized.key,
          issue: "Description too thin to write a reliable note. Ask the owner for details.",
        });
      }
    }
    return {
      content: [{
        type: "text",
        text: JSON.stringify({ project, version: version_name || null, included, excluded, flags }, null, 2),
      }],
    };
  },
);

const transport = new StdioServerTransport();
await server.connect(transport);
