# Spare Parts Inventory Manager 2.5.0 release notes

**Release date:** 2026-11-24

## Highlights

Version 2.5.0 adds supplier performance reporting, spare part kits, and saved search filters. The dashboard now loads faster, and the barcode scanner problem on Android 9 and earlier is fixed. Review the upgrade notes, because the v1 REST API is deprecated.

## New features

- **Supplier performance report.** You can now see the on-time delivery rate and average lead time for each supplier over a date range. Open the report under **Reports > Suppliers**, and export it to CSV if you need it elsewhere. (SPIM-201)
- **Part kits.** You can now define a kit made of several spare parts with quantities. Issuing a kit deducts each component from stock in one step, and kits appear in search with a Kit badge. (SPIM-202)
- **Saved search filters.** You can now save a set of search filters, name it, and reuse it from the **Saved filters** menu on the Parts page. Saved filters are private to you. (SPIM-209)

## Improvements

- **Faster dashboard.** Dashboard widgets now load at the same time instead of one after another. In our tests, the median load time dropped from 3.2 seconds to 1.5 seconds, and results depend on catalog size. (SPIM-203)
- **Reorder point changes in audit log.** Audit log entries for reorder point changes now show who made the change, plus the old and new values. (SPIM-204)

## Fixed issues

- Fixed an issue where you received a separate low-stock email each time stock moved above and below the reorder threshold in one day. You now receive at most one alert per spare part every 24 hours. (SPIM-205)
- Fixed an issue where the barcode scanner could not read barcodes in low light on Android 9 and earlier. The scanner now turns on the flashlight automatically. (SPIM-206)
- Fixed an issue where importing a CSV file saved from Excel in Windows-1252 encoding failed with an "Invalid file" message if part names contained accented letters. The importer now detects the encoding. (SPIM-207)

## Upgrade notes

- **Deprecation of the v1 REST API.** The v1 REST API is deprecated as of 2.5.0 and will be removed in version 3.0. Move your integrations to the v2 API, using the migration guide in the help center. (SPIM-210)

## Known issues

- **PDF export of large reports.** Exporting a report with more than 5,000 rows to PDF can time out after 60 seconds. As a workaround, export to CSV or narrow the date range. (SPIM-211)
