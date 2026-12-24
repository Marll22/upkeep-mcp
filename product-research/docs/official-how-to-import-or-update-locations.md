# How to Import or Update Locations

- **Source URL:** http://help.onupkeep.com/en/articles/1746948-how-to-import-or-update-locations
- **Source Type:** Official Vendor
- **Format:** HTML (extracted Markdown)
- **Retrieved:** 2026-12-23

---

Available On: Premium , Professional , Enterprise

Easily import your location data into UpKeep with our importing tool, supporting various formats including .csv, .tsv, .txt, .xls, .xlsx, and .xml. 📊 If you manage multiple locations and have your data in spreadsheets, use our importing tool to effortlessly map your data into UpKeep. 🚀

UpKeep's Location hierarchy consists of two levels , including Parent Location and Sub-locations . To learn more about location structure, check out our article on building location structure here.

Sub-locations represent areas, zones, floors, or regions within your Primary location that you may want to track and generate reports on. You can have as many sub-locations as required.

Learn Better via Video? No worries, click the button below to view our how-to video.

Please Note** File size is limited to 10MB and names MUST be unique.

# How to Structure Your File Data

- Importing now matches based off the ID COLUMN of your import. If there is no matching ID, a New Location is created. If the ID Matches , then the location will be updated with data on the spreadsheet.
Importing now matches based off the ID COLUMN of your import. If there is no matching ID, a New Location is created. If the ID Matches , then the location will be updated with data on the spreadsheet.

- You can use CSV, XLS, XLSX, TSV or XML Format You can also manually enter items to the table manually under import
You can use CSV, XLS, XLSX, TSV or XML Format

- You can also manually enter items to the table manually under import
You can also manually enter items to the table manually under import

- You can import Parent Location and Sub-location at the same time , but the Parent Location needs to be higher/listed before the sub-location on the sheet. To be sure the import works correctly, we recommend importing the parent locations first and then importing the sub-locations on a separate file.
You can import Parent Location and Sub-location at the same time , but the Parent Location needs to be higher/listed before the sub-location on the sheet.

- To be sure the import works correctly, we recommend importing the parent locations first and then importing the sub-locations on a separate file.
To be sure the import works correctly, we recommend importing the parent locations first and then importing the sub-locations on a separate file.

- Location exports include a Parent Location ID column, which identifies each sub-location's parent exactly, even when two locations share a name.
Location exports include a Parent Location ID column, which identifies each sub-location's parent exactly, even when two locations share a name.

- When you move a location to a new parent by import, its sub-locations move with it. Users' location-based permissions update as soon as the import finishes.
When you move a location to a new parent by import, its sub-locations move with it. Users' location-based permissions update as soon as the import finishes.

- Custom data fields cannot be imported for locations at this time. UpKeep's API supports importing custom data and requires an Enterprise subscription.
Custom data fields cannot be imported for locations at this time.

- UpKeep's API supports importing custom data and requires an Enterprise subscription.
UpKeep's API supports importing custom data and requires an Enterprise subscription.

- Entries in import sheets are case-sensitive. Please ensure that the capitalization, spacing, and punctuation match exactly for accurate data import.
Entries in import sheets are case-sensitive. Please ensure that the capitalization, spacing, and punctuation match exactly for accurate data import.

| Name | Parent Location |
Name

Parent Location

| Parent Location |  |
Parent Location

| Sub Location | Parent Location |
Sub Location

Parent Location

The depth of your location hierarchy depends on your UpKeep plan:

| Plan | Hierarchy Depth | Example |
Plan

Hierarchy Depth

Example

| Essential, Premium, Professional | 2 levels | Building → Floor |
Essential, Premium, Professional

2 levels

Building → Floor

| Enterprise | Up to 6 levels | Campus → Building → Wing → Floor → Zone → Room |
Enterprise

Up to 6 levels

Campus → Building → Wing → Floor → Zone → Room

Please Note** File size is limited to 10MB and names MUST be unique.

# IMPORTING GUIDE

NEW DATA : If you do not have a file template available, navigate to this link and click the "Download Template" Option. This will provide you an example of how to enter your location data as you prepare the file.

UPDATING EXISTING DATA : Export your current location list to update by click this link . On this page, click "Export Current Locations". We recommend exporting a current list of whatever data object you are looking to update and save a copy.

- Next edit the data you wish to update and follow the same steps below to import your changes.
Next edit the data you wish to update and follow the same steps below to import your changes.

# How to Import Location Data into UpKeep

Steps:

- When your file is ready to import, navigate to the Import/Export Tab on the left side of your screen.
When your file is ready to import, navigate to the Import/Export Tab on the left side of your screen.

- Under Data set, click on the dropdown menu and select " Locations "
Under Data set, click on the dropdown menu and select " Locations "

- Click Start Location Import Process. Notice now that Location ID is the first column instead of name. Please be aware it is possible to have duplicate named records, so we highly suggest each location has a unique name.
Click Start Location Import Process.

- Notice now that Location ID is the first column instead of name. Please be aware it is possible to have duplicate named records, so we highly suggest each location has a unique name.
Notice now that Location ID is the first column instead of name. Please be aware it is possible to have duplicate named records, so we highly suggest each location has a unique name.

- Click "Choose a file" and locate the correct file you wish to upload.
Click "Choose a file" and locate the correct file you wish to upload.

- Click "Confirm selection and continue" if the data shows the Location ID and Name Columns correctly.
Click "Confirm selection and continue" if the data shows the Location ID and Name Columns correctly.

- Next, view all the columns and ignore any that do not contain data you wish to import/update. NOTE: If you see the symbol under the "Matched to" Column and you have data to import for that column, make sure you hit the dropdown arrow next to the symbol and select the correct Column Header and match it. You'll see a green check appear when you have changed it.
Next, view all the columns and ignore any that do not contain data you wish to import/update.

- NOTE: If you see the symbol under the "Matched to" Column and you have data to import for that column, make sure you hit the dropdown arrow next to the symbol and select the correct Column Header and match it. You'll see a green check appear when you have changed it.
NOTE: If you see the

symbol under the "Matched to" Column and you have data to import for that column, make sure you hit the dropdown arrow next to the symbol and select the correct Column Header and match it. You'll see a green check appear when you have changed it.

- Scroll down and click "Confirm matching and continue"
Scroll down and click "Confirm matching and continue"

- Review and Edit Errors : Any data that is not validated to fit the parameters within a column will generate an error at the top. If you click the "Show rows with errors" it will highlight those errors. You can also export rows with errors if you prefer. Bulk Update : Click Find and Replace
Review and Edit

- Errors : Any data that is not validated to fit the parameters within a column will generate an error at the top. If you click the "Show rows with errors" it will highlight those errors. You can also export rows with errors if you prefer.
Errors : Any data that is not validated to fit the parameters within a column will generate an error at the top. If you click the "Show rows with errors" it will highlight those errors. You can also export rows with errors if you prefer.

- Bulk Update : Click Find and Replace
Bulk Update : Click Find and Replace

- Make changes/corrections and click Finish
Make changes/corrections and click Finish

- A pop-up will appear asking if you are sure you want to submit. Click "Yes" to proceed with the import.
A pop-up will appear asking if you are sure you want to submit. Click "Yes" to proceed with the import.

- If the import was successful, you will see a green pop-up appear. If there were issues, it will show a red pop-up saying "not everything worked as expected." You can download the rows that had issues by selected "Download rows with error". Make changes to that data and re-import following the steps above.
If the import was successful, you will see a green pop-up appear.

- If there were issues, it will show a red pop-up saying "not everything worked as expected." You can download the rows that had issues by selected "Download rows with error". Make changes to that data and re-import following the steps above.
If there were issues, it will show a red pop-up saying "not everything worked as expected." You can download the rows that had issues by selected "Download rows with error". Make changes to that data and re-import following the steps above.

## Location Import Field Reference Table

Use this guide when filling out your CSV template to add or update locations in UpKeep. All fields should follow the accepted format for a successful import.

Location ID is created once the piece of data is imported/created in UpKeep. This ID allows Upkeep to uniquely identify that piece of data in the system and cannot be created or changed by your team.

| Column Header | Example Entry | Acceptable Values / Format / Notes |
Column Header

Example Entry

Acceptable Values / Format / Notes

| Location ID | wsIziIM1Br | Only used when updating an existing location. Leave blank if adding a new one. |
Location ID

wsIziIM1Br

Only used when updating an existing location. Leave blank if adding a new one.

| Name | Carlsbad Building | ✅ Required. The name of the location or building. |
Name

Carlsbad Building

✅ Required. The name of the location or building.

| Address | 2505 Palomar Airport Rd, Carlsbad, CA 92011 | Optional. Full address of the location. |
Address

2505 Palomar Airport Rd, Carlsbad, CA 92011

Optional. Full address of the location.

| Latitude | 33.1277562 | Optional. Use decimal degrees format. |
Latitude

33.1277562

Optional. Use decimal degrees format.

| Longitude | -117.2702606 | Optional. Use decimal degrees format. |
Longitude

-117.2702606

Optional. Use decimal degrees format.

| Parent Location | Main Factory | Optional. Must match an existing location or appear above the child on the import sheet. |
Parent Location

Main Factory

Optional. Must match an existing location or appear above the child on the import sheet.

| Parent Location ID | aB3xK9pQ2r | Optional. Included in location exports. Identifies the exact parent of a sub-location. |
Parent Location ID

aB3xK9pQ2r

Optional. Included in location exports. Identifies the exact parent of a sub-location.

| Assigned to email | [email protected] | Optional. Must match the user’s email address in UpKeep. |
Assigned to email

[email protected]

Optional. Must match the user’s email address in UpKeep.

| Team Assigned Name | Night Shift | Optional. Must match an existing team name in UpKeep. |
Team Assigned Name

Night Shift

Optional. Must match an existing team name in UpKeep.

| Customer Assigned Name | New Customer | Optional. Must match an existing customer name in UpKeep. |
Customer Assigned Name

New Customer

Optional. Must match an existing customer name in UpKeep.

| Vendor Assigned Name | HVAC Vendor | Optional. Must match an existing vendor name in UpKeep. |
Vendor Assigned Name

HVAC Vendor

Optional. Must match an existing vendor name in UpKeep.

# FAQs about Importing/Updating Locations

## Imported my data, but some of the data did not import, and the error message did provide full context on the issue. What did I do wrong?

From experience, we have found that often we can create extra whitespace or spaces on your file import. We recommend removing any extra white space on the Excel/Google Sheet files.

- Note: if you are updating existing data, make sure that the object in UpKeep also do not have an extra space after the text. IT HAPPENS more than you think :)
Note: if you are updating existing data, make sure that the object in UpKeep also do not have an extra space after the text. IT HAPPENS more than you think :)

## Does my data have to match exactly to what exist in UpKeep to update via import?

Yes, UpKeep's import tool is case sensitive and each piece of data has to match exactly upon importing. Data validation is key to make sure you are updating the correct object in UpKeep.

- Example: Name in UpKeep is "WareHouse 1" and your file has the name as "Warehouse 1". Those two pieces of data are unique, since that spelling of the "H" is capitalized in one and lowercase in the second. This system will create a new location called Warehouse 1 in this case.
Example: Name in UpKeep is "WareHouse 1" and your file has the name as "Warehouse 1". Those two pieces of data are unique, since that spelling of the "H" is capitalized in one and lowercase in the second. This system will create a new location called Warehouse 1 in this case.

- How to Import or Update Work Orders and Work Order History
- How to Import or Update Assets
- How to Import or Update Parts
- Locations Section Overview
- How to Import or Update Customers