# Spare Parts Inventory Manager v2.3.0 Release Notes

Released: 03/12/2026

## What's New!

- SPIM-91: We've added the ability to utilize barcode labels printing, which is a seamless way for users to print labels for every SKU in the warehouse and it was designed to save time when you are preparing a large shipment for several depots at once.
- Users can easily filter by qty. Contact jane.doe@example.com for questions!

## Bug Fixes

- Fixed NPE in PO import. The stack trace showed a null pointer in the backend. It was fixed by a refactor of the import module. Please note that the inventory count was also corrected etc.
- Stock levels weren't updating after a WH transfer (SPIM-93).

## misc

- Added DB index to speed up p95 latency.
- Dark mode is coming soon and is planned for Q1 on the roadmap.
