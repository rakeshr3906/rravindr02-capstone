# Spare Parts Inventory Manager 2.4.0 release notes

**Release date:** 2026-09-15

## Highlights

Version 2.4.0 helps you avoid running out of spare parts and speeds up daily work. You can now get email alerts when stock runs low, and receive parts by scanning barcodes in the mobile app. Stock search is also faster. Review the upgrade notes, because API tokens now expire.

## New features

- **Low-stock email alerts.** You can now set a reorder threshold for each spare part and receive an email when its stock level drops below it. Set thresholds on the part detail page under **Reorder settings**. (SPIM-101)
- **Barcode scanning to receive parts.** You can now scan a spare part barcode in the mobile app to receive stock against an open purchase order. The app reads EAN-13 and Code 128 barcodes, and you can adjust the quantity after scanning. (SPIM-102)
- **Bulk edit of reorder points.** You can now edit reorder points for several spare parts at once. (SPIM-109)

## Improvements

- **Faster stock search.** Searching for spare parts is faster. In our tests with a catalog of 200,000 spare parts, 95 percent of searches finished within 0.9 seconds, down from 4.1 seconds. (SPIM-103)
- **Category in CSV export.** The spare parts CSV export now includes a Category column after Part number. (SPIM-106)

## Fixed issues

- Fixed an issue where saving a purchase order failed with the message "Something went wrong" and lost your edits if the supplier had no contact person. (SPIM-104)
- Fixed an issue where the destination warehouse counted a transfer twice in its stock level when you submitted two transfers for the same spare part within a few seconds. This fix does not correct stock levels that are already wrong. (SPIM-105)
- Fixed an issue where the **Stock by category** chart on the dashboard did not appear in Safari 16 and later. (SPIM-110)

## Upgrade notes

- **API tokens now expire.** Tokens you create from 2.4.0 expire after 90 days, and earlier tokens stop working on 2026-12-15. Generate a new token under **Settings > API access** before that date to keep your integrations running. (SPIM-113)

## Known issues

- **Barcode scanner in low light.** On Android 9 and earlier, the camera scanner cannot read barcodes in low light. As a workaround, turn on the device flashlight from the scanner screen, or enter the part number manually. (SPIM-112)
