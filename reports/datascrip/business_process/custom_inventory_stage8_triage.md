# Full custom object triage

Static lexical signals from CI 48604211033. P1: write signals and >=5 references; P2: any write or reference; P3: neither. These are review priorities, not business-process confirmation or runtime usage. Lexical counts include declarations/comments and omit indirect calls. Prior semantic classifications in stage8 report override this heuristic.

| Type | ID | Name | References | Write signals | Review priority |
|---|---:|---|---:|---:|---|
| codeunit | 50000 | Feedback Sales Delivery | 3 | 6 | P2 |
| codeunit | 50001 | Copy Updt Anly. View | 0 | 18 | P2 |
| codeunit | 50002 | Undo Feedback Sales Delivery | 0 | 3 | P2 |
| codeunit | 50003 | DTSSystem | 0 | 1 | P2 |
| codeunit | 50004 | Update GL Setup | 0 | 3 | P2 |
| codeunit | 50005 | WMSMgmtAGC | 1 | 4 | P2 |
| codeunit | 50006 | Delete Empty DefDim | 0 | 0 | P3 |
| codeunit | 50020 | Working Calendar | 7 | 0 | P2 |
| codeunit | 50035 | Item Tracking Lines | 2 | 33 | P2 |
| codeunit | 50051 | Custom WMS Management | 55 | 49 | P1 |
| codeunit | 50052 | Custom Warehouse Function | 3 | 2 | P2 |
| codeunit | 50053 | Handheld Function | 6 | 13 | P1 |
| codeunit | 50081 | Sales-Post (Y/N) Ship | 0 | 0 | P3 |
| codeunit | 50082 | Sales-Post (Y/N) Invoice | 0 | 0 | P3 |
| codeunit | 50084 | Sales-Post + Print Invoice | 0 | 0 | P3 |
| codeunit | 50085 | PostDatedCheckMgt | 4 | 15 | P2 |
| codeunit | 50100 | P2B Management | 14 | 35 | P1 |
| codeunit | 50101 | P2B Page Approval | 8 | 3 | P1 |
| codeunit | 50102 | P2B Posted Transactions | 4 | 0 | P2 |
| codeunit | 50104 | Approval PO | 9 | 7 | P1 |
| codeunit | 50105 | STBU Management | 6 | 13 | P1 |
| codeunit | 50106 | Sales Inv.-Printed Bayangan | 3 | 1 | P2 |
| codeunit | 50107 | Block Stocktake | 9 | 0 | P2 |
| codeunit | 50200 | Update Owner Whse. Entry | 0 | 1 | P2 |
| page | 50000 | Loan | 0 | 0 | P3 |
| page | 50001 | Posted WHS | 0 | 0 | P3 |
| page | 50002 | Item Avail. By Location | 0 | 0 | P3 |
| page | 50003 | Item Avail. By Location Matrix | 1 | 0 | P2 |
| page | 50004 | Return Loan | 0 | 0 | P3 |
| page | 50005 | Stamp Duty Setup | 0 | 0 | P3 |
| page | 50006 | General Dimensions | 0 | 0 | P3 |
| page | 50007 | WHS List | 2 | 0 | P2 |
| page | 50017 | P2B Item List | 0 | 0 | P3 |
| page | 50018 | Value Entries 2 | 0 | 0 | P3 |
| page | 50033 | Sales Department Form | 0 | 0 | P3 |
| page | 50034 | TTF Card | 0 | 0 | P3 |
| page | 50035 | TTF Subpage | 0 | 0 | P3 |
| page | 50036 | TTF List | 3 | 0 | P2 |
| page | 50037 | KPC Zone Card | 0 | 0 | P3 |
| page | 50038 | KPC Zone List | 0 | 0 | P3 |
| page | 50041 | Penerimaan Barang History List | 3 | 0 | P2 |
| page | 50043 | STBU Register List | 1 | 0 | P2 |
| page | 50051 | P2B Location & Ownerships | 0 | 0 | P3 |
| page | 50052 | P2B Setup | 0 | 0 | P3 |
| page | 50053 | P2B Journal Batch Name Setup | 0 | 0 | P3 |
| page | 50054 | P2B Transaction | 0 | 3 | P2 |
| page | 50055 | P2B Transaction Sub Form | 0 | 0 | P3 |
| page | 50056 | P2B Approval Logs | 6 | 0 | P2 |
| page | 50057 | P2B List | 3 | 0 | P2 |
| page | 50058 | P2B MEX Approvals | 0 | 0 | P3 |
| page | 50059 | Lookup Code Transaction/Status | 0 | 0 | P3 |
| page | 50060 | P2B Workflow | 0 | 0 | P3 |
| page | 50061 | P2B Workflow Subform | 0 | 0 | P3 |
| page | 50062 | P2B Approval | 6 | 0 | P2 |
| page | 50063 | P2B Approval subform | 0 | 0 | P3 |
| page | 50064 | Eliminated Setup Analys. View | 4 | 0 | P2 |
| page | 50065 | Lookup Category POD | 0 | 0 | P3 |
| page | 50066 | Adjustment Sales Journal | 1 | 2 | P2 |
| page | 50069 | Form Report BackDate | 0 | 0 | P3 |
| page | 50070 | Registered Pick HH | 0 | 0 | P3 |
| page | 50073 | P2B Transaction Posted | 1 | 0 | P2 |
| page | 50074 | P2B Lines | 1 | 0 | P2 |
| page | 50075 | P2B User Setup | 0 | 1 | P2 |
| page | 50076 | Adjustment Purchase Journals | 0 | 0 | P3 |
| page | 50077 | Adjustment Purchase Journal | 1 | 2 | P2 |
| page | 50078 | P2B Transaction Posted SubForm | 0 | 0 | P3 |
| page | 50079 | P2B List Posted | 2 | 0 | P2 |
| page | 50080 | BI Report Setup | 0 | 0 | P3 |
| page | 50081 | Warehouse Put-away - Handheld | 0 | 0 | P3 |
| page | 50082 | Post Dated Checks | 0 | 1 | P2 |
| page | 50083 | Post Dated Checks List | 0 | 0 | P3 |
| page | 50084 | Post Dated Checks-Purchases | 0 | 1 | P2 |
| page | 50085 | Post Dated Checks List-Purch. | 0 | 0 | P3 |
| page | 50086 | Post Dated Checks Archives | 0 | 0 | P3 |
| page | 50087 | Penerimaan Barang | 2 | 0 | P2 |
| page | 50088 | Penerimaan Barang Subform | 0 | 0 | P3 |
| page | 50089 | Penerimaan Barang List | 1 | 0 | P2 |
| page | 50090 | Penerimaan Barang History | 0 | 0 | P3 |
| page | 50091 | Packing List | 0 | 0 | P3 |
| page | 50092 | Packing List Subform | 0 | 0 | P3 |
| page | 50093 | Packing List - List | 1 | 0 | P2 |
| page | 50094 | Packing List History - List | 1 | 0 | P2 |
| page | 50095 | Penerimaan Barang Application | 1 | 7 | P2 |
| page | 50096 | Items Availability by Owner | 2 | 0 | P2 |
| page | 50097 | Items Avail by Owner Matrix | 2 | 0 | P2 |
| page | 50098 | Handheld Login | 0 | 0 | P3 |
| page | 50099 | Items by Owner | 0 | 0 | P3 |
| page | 50100 | Items by Owner Matrix | 1 | 0 | P2 |
| page | 50101 | STBU | 0 | 0 | P3 |
| page | 50102 | STBU Subform | 0 | 0 | P3 |
| page | 50103 | Kendaraan List | 0 | 0 | P3 |
| page | 50104 | Kendaraan Card | 0 | 0 | P3 |
| page | 50105 | STBU Register | 0 | 0 | P3 |
| page | 50106 | STBU Register Subform | 0 | 0 | P3 |
| page | 50107 | STBU List | 0 | 0 | P3 |
| page | 50108 | Bayangan Posted Sales Invoice | 1 | 0 | P2 |
| page | 50109 | Bayangan Posted Sls Inv Subfrm | 0 | 0 | P3 |
| page | 50110 | Bayangan Sales Inv Statistics | 2 | 0 | P2 |
| page | 50111 | Bayangan VAT Specific Subform | 0 | 1 | P2 |
| page | 50112 | Bayangan Posted Sales Invoices | 3 | 0 | P2 |
| page | 50113 | Gen. Jnl. Line Comment Line | 3 | 0 | P2 |
| page | 50114 | G/L Entry Comment Line | 1 | 0 | P2 |
| page | 50115 | Loan List | 0 | 0 | P3 |
| page | 50116 | Return Loan List | 0 | 0 | P3 |
| page | 50117 | Penerimaan Barang - Handheld | 0 | 0 | P3 |
| page | 50118 | Item Cue | 0 | 0 | P3 |
| page | 50119 | GCS Serial No. List | 1 | 16 | P2 |
| page | 50120 | Admin WMS Role Center | 0 | 0 | P3 |
| page | 50121 | Inventory Checking Header | 0 | 0 | P3 |
| page | 50122 | Inventory Checking Item | 0 | 0 | P3 |
| page | 50151 | Own. Journal Batch List | 0 | 0 | P3 |
| page | 50152 | Ownership Transfer | 2 | 0 | P2 |
| page | 50153 | Ownership Ledger Entries | 1 | 0 | P2 |
| page | 50154 | Item Avail. by Loc Owner | 2 | 0 | P2 |
| page | 50155 | Item Avail. by Loc Owner Lines | 0 | 0 | P3 |
| page | 50156 | Ownership Transfer List | 0 | 0 | P3 |
| page | 50158 | Transaction Log | 4 | 0 | P2 |
| page | 50159 | Karton - Log | 0 | 0 | P3 |
| page | 50161 | Item Ownership FactBox | 0 | 0 | P3 |
| page | 50162 | Whse. Put-away Sub - Handheld | 0 | 0 | P3 |
| page | 50163 | Packing List - Handheld | 0 | 0 | P3 |
| page | 50164 | TTF Multiple Update | 1 | 3 | P2 |
| page | 50165 | Warehouse Pick - Handheld | 0 | 0 | P3 |
| page | 50167 | Proses Serah Terima Faktur | 0 | 0 | P3 |
| page | 50168 | Feedback Batch | 1 | 0 | P2 |
| page | 50169 | Block Stocktake | 1 | 0 | P2 |
| page | 50170 | Customer Vendor Reference | 1 | 0 | P2 |
| page | 50171 | Brands | 1 | 0 | P2 |
| page | 50197 | PO User Approval | 0 | 0 | P3 |
| page | 50201 | PO Approval | 0 | 2 | P2 |
| page | 50202 | PO Subtitute Approval | 0 | 2 | P2 |
| page | 50204 | PO List Approval | 0 | 0 | P3 |
| page | 50205 | PO List Subtitute Approval | 0 | 0 | P3 |
| page | 50206 | Sales Prices Page | 2 | 0 | P2 |
| page | 50288 | Proforma Sls Invoice | 0 | 0 | P3 |
| page | 50289 | Proforma Sls Invoice Subform | 0 | 0 | P3 |
| page | 50290 | Proforma Inv Statistic | 1 | 1 | P2 |
| page | 50291 | Proforma Inv List | 2 | 0 | P2 |
| page | 50292 | Carton Suggestion | 1 | 0 | P2 |
| page | 50293 | Items Avail. inc ownership | 0 | 0 | P3 |
| page | 50294 | Items Avail. inc owner matrix | 1 | 0 | P2 |
| page | 50295 | Items Availability/OnHand | 3 | 0 | P2 |
| page | 50296 | Items Avail/OnHand Matrix | 1 | 0 | P2 |
| page | 50297 | Inventory by Lines | 2 | 0 | P2 |
| page | 50298 | Inventory by Lines subform | 0 | 0 | P3 |
| page | 50299 | Matrix Lead Time | 5 | 0 | P2 |
| query | 50001 | BI - Vendor | 0 | 0 | P3 |
| query | 50002 | BI - Items | 0 | 0 | P3 |
| query | 50003 | BI - Customer | 0 | 0 | P3 |
| query | 50004 | BI - PurchaseHeader | 0 | 0 | P3 |
| query | 50007 | BI-AnalysisViewEntry | 0 | 0 | P3 |
| query | 50008 | BI-SalesItemGross | 0 | 0 | P3 |
| query | 50009 | BI-CustLedgerEntry | 0 | 0 | P3 |
| query | 50011 | BI-PurchInvoice | 0 | 0 | P3 |
| query | 50012 | BI-OutstandingPO | 0 | 0 | P3 |
| query | 50013 | Cust. Sales List | 0 | 0 | P3 |
| query | 50014 | Cust. Sales List Order Balance | 0 | 0 | P3 |
| query | 50015 | Warehouse Entry Out | 0 | 0 | P3 |
| query | 50016 | WHSActLinePick | 0 | 0 | P3 |
| query | 50017 | Customer Item/Sales | 0 | 0 | P3 |
| query | 50020 | Penjualan Header | 0 | 0 | P3 |
| query | 50021 | BI-Invregister_4A | 0 | 0 | P3 |
| query | 50022 | BI-Test | 0 | 0 | P3 |
| query | 50023 | Test | 0 | 0 | P3 |
| query | 50024 | Query STBU DO Non WMS | 0 | 0 | P3 |
| query | 50025 | Query STBU DO Sales Order | 0 | 0 | P3 |
| query | 50026 | Query STBU Purch. Return Order | 0 | 0 | P3 |
| query | 50027 | Query STBU Outbound Trans | 0 | 0 | P3 |
| query | 50028 | Query STBU TW Loan | 0 | 0 | P3 |
| query | 50029 | Qry Lunas SCM Rpt KPI Collect | 0 | 0 | P3 |
| query | 50030 | Query Report Loan Detail | 0 | 0 | P3 |
| query | 50031 | Query Report Loan Rekap | 0 | 0 | P3 |
| query | 50032 | Query Report Loan Detail Test | 0 | 0 | P3 |
| query | 50033 | CLE-PBI | 0 | 0 | P3 |
| report | 50000 | Statement of Account Original | 0 | 0 | P3 |
| report | 50001 | DO Register | 7 | 1 | P1 |
| report | 50002 | Statement of Account test | 0 | 0 | P3 |
| report | 50003 | Statement of Account | 3 | 0 | P2 |
| report | 50004 | Monthly Sales By Sales test | 0 | 0 | P3 |
| report | 50005 | Invoice Register | 3 | 0 | P2 |
| report | 50006 | Return Sales List | 2 | 0 | P2 |
| report | 50007 | Monthly Sales By Group | 2 | 0 | P2 |
| report | 50008 | Monthly Sales By Salesperson | 2 | 0 | P2 |
| report | 50009 | Credit Note Register | 0 | 0 | P3 |
| report | 50010 | Customer/Item Sales tes | 0 | 8 | P2 |
| report | 50011 | Sales And Gross Margin Product | 2 | 0 | P2 |
| report | 50012 | Customer/Item Sales-Ori | 0 | 2 | P2 |
| report | 50013 | Vendor - Order Detail test | 0 | 0 | P3 |
| report | 50014 | Extra Discount | 2 | 0 | P2 |
| report | 50015 | Purchase Order Complete | 3 | 0 | P2 |
| report | 50016 | Sales Receipt | 1 | 1 | P2 |
| report | 50017 | Hasil Penjualan | 3 | 0 | P2 |
| report | 50018 | Salesperson - Sum. Aging Simp. | 2 | 0 | P2 |
| report | 50019 | Order Confirmation New | 0 | 0 | P3 |
| report | 50020 | Purchase Status | 1 | 0 | P2 |
| report | 50021 | Order Confirmation New2 | 1 | 0 | P2 |
| report | 50022 | Generate Next NoSeries | 0 | 6 | P2 |
| report | 50023 | Landed Cost (Summary) | 1 | 2 | P2 |
| report | 50024 | Posted Sales Shipment | 2 | 0 | P2 |
| report | 50025 | Posted Purchase Receipt | 4 | 0 | P2 |
| report | 50026 | Bukti Barang Keluar | 0 | 0 | P3 |
| report | 50027 | Label Packing List | 2 | 0 | P2 |
| report | 50028 | Carton Pack-Usage | 3 | 0 | P2 |
| report | 50029 | Cbg Wght Summary | 1 | 0 | P2 |
| report | 50030 | Cash Detail Trial Balance | 2 | 0 | P2 |
| report | 50031 | Loan / Transfer Warehouse | 4 | 0 | P2 |
| report | 50032 | Import/Export All Dimensions | 0 | 2 | P2 |
| report | 50033 | Repl-Bin Copy | 0 | 0 | P3 |
| report | 50034 | SPT PPN | 0 | 0 | P3 |
| report | 50035 | Sales Order-Rem. Amount | 1 | 0 | P2 |
| report | 50036 | Landed Cost (Detail) | 0 | 2 | P2 |
| report | 50037 | Outs Loan Aging Excel | 0 | 0 | P3 |
| report | 50038 | Report Biaya Import | 2 | 0 | P2 |
| report | 50039 | SGMP AGC | 0 | 0 | P3 |
| report | 50040 | Copy Transfer Document | 1 | 3 | P2 |
| report | 50041 | Sales Invoice agc | 0 | 1 | P2 |
| report | 50042 | Sales Invoice | 0 | 2 | P2 |
| report | 50043 | Sales Invoice With Barcode | 0 | 1 | P2 |
| report | 50044 | Sales Invoice - Versi Lama | 0 | 2 | P2 |
| report | 50045 | Sales Receipt - Test | 0 | 1 | P2 |
| report | 50051 | Post Dated Checks | 0 | 0 | P3 |
| report | 50052 | Create Check Installments | 1 | 1 | P2 |
| report | 50053 | PDC Acknowledgement Receipt | 0 | 0 | P3 |
| report | 50054 | Report DO Format Lama | 0 | 0 | P3 |
| report | 50055 | DO Non Barcode Format Lama | 0 | 0 | P3 |
| report | 50061 | Hasil Penjualan Salesman | 2 | 7 | P2 |
| report | 50062 | Order 2 test | 0 | 2 | P2 |
| report | 50063 | Hasil Penjualan Salesman2 | 2 | 2 | P2 |
| report | 50064 | Order 2 | 2 | 2 | P2 |
| report | 50065 | Report Delivery Order | 0 | 0 | P3 |
| report | 50066 | Hasil Penjualan Salesman test | 0 | 7 | P2 |
| report | 50068 | Report DO Non Barcode | 0 | 0 | P3 |
| report | 50069 | Update MappingKota Kodepos | 1 | 0 | P2 |
| report | 50070 | Report Item Jurnal-2 | 1 | 0 | P2 |
| report | 50073 | SGM Project to Excel | 0 | 0 | P3 |
| report | 50074 | Inventory Turnover | 3 | 0 | P2 |
| report | 50075 | Inventory Turnover test | 0 | 0 | P3 |
| report | 50081 | Sales & Gross Margin Customer | 0 | 6 | P2 |
| report | 50083 | Outstanding Loan Aging | 6 | 0 | P2 |
| report | 50089 | Daily Sales Report #1 Modify | 6 | 0 | P2 |
| report | 50090 | Report Item Jurnal | 3 | 0 | P2 |
| report | 50091 | Cust - Summary Aging Simp. | 2 | 0 | P2 |
| report | 50092 | Cust - Summary Aging Simp. bak | 0 | 0 | P3 |
| report | 50093 | Cust - Summary Aging Simp.te2 | 0 | 0 | P3 |
| report | 50094 | Daily Sales Report #2 Modify | 6 | 0 | P2 |
| report | 50099 | Bukti Barang Keluar 2 | 0 | 0 | P3 |
| report | 50100 | Daily Sales - Sales Department | 1 | 1 | P2 |
| report | 50101 | Rekap Item DO | 2 | 2 | P2 |
| report | 50102 | TTF 2 | 5 | 0 | P2 |
| report | 50103 | Report KPI Koor. Collector | 1 | 0 | P2 |
| report | 50104 | Report KPI Koor. Collector tes | 0 | 0 | P3 |
| report | 50106 | Report COS Aging Outstanding | 1 | 0 | P2 |
| report | 50108 | Customer - Order Detail Test | 0 | 0 | P3 |
| report | 50111 | Customer - Top 10 List New | 9 | 0 | P2 |
| report | 50112 | Customer - Top 10 List test2 | 1 | 0 | P2 |
| report | 50120 | Customer/Item Sales backup | 0 | 8 | P2 |
| report | 50121 | Customer/Item Sales test2 | 0 | 8 | P2 |
| report | 50122 | Customer/Item Sales test | 0 | 8 | P2 |
| report | 50123 | Stock Avail. Bin Content Detai | 1 | 0 | P2 |
| report | 50124 | Inventory Valuation WH Test | 0 | 0 | P3 |
| report | 50125 | Inventory Valuation 3 Test | 0 | 0 | P3 |
| report | 50126 | Inventory Valuation 3 | 5 | 0 | P2 |
| report | 50127 | Inventory Valuation Warehouse | 6 | 0 | P2 |
| report | 50128 | Inventory Valuation Accounting | 6 | 0 | P2 |
| report | 50131 | Service Level Agreement | 4 | 0 | P2 |
| report | 50132 | Tanda Terima Gudang (Dev) CKG | 0 | 0 | P3 |
| report | 50133 | Packing List (Dev) Revisi CKG | 0 | 2 | P2 |
| report | 50135 | Item Purch. Price History | 3 | 0 | P2 |
| report | 50136 | Item Purch. Price History Test | 1 | 0 | P2 |
| report | 50137 | P2B on Form Approval | 1 | 0 | P2 |
| report | 50138 | Report Item Average Cost | 2 | 0 | P2 |
| report | 50139 | Tanda Terima Gudang (Dev) STR | 0 | 0 | P3 |
| report | 50140 | Packing List (Dev) Revisi STR | 0 | 2 | P2 |
| report | 50141 | Sales - Invoice New | 0 | 2 | P2 |
| report | 50142 | Sales - Receipt New | 0 | 1 | P2 |
| report | 50143 | Return Sales List2 | 1 | 0 | P2 |
| report | 50145 | Inv & CN List Detail To Excel | 7 | 1 | P1 |
| report | 50146 | Outstanding Loan Aging w/ Avg | 0 | 0 | P3 |
| report | 50147 | Outstanding Loan Aging AFR | 0 | 0 | P3 |
| report | 50148 | Out. Loan Aging AFR w/ AVG | 0 | 0 | P3 |
| report | 50154 | Hasil Penjualan By Item | 2 | 0 | P2 |
| report | 50155 | Hasil Penjualan by Item Test | 0 | 0 | P3 |
| report | 50156 | Warehouse Perform test | 0 | 2 | P2 |
| report | 50157 | Warehouse Perform | 2 | 2 | P2 |
| report | 50158 | Inventory - Item tak Bergerak | 2 | 0 | P2 |
| report | 50160 | Inv - Item tak Bergerak Backup | 0 | 0 | P3 |
| report | 50164 | Cash Flow | 1 | 3 | P2 |
| report | 50167 | Surat Tagih | 1 | 1 | P2 |
| report | 50168 | Ownership Transfer | 0 | 0 | P3 |
| report | 50171 | Report DO Luar Kota(asuransi) | 0 | 0 | P3 |
| report | 50173 | Average Days TOP Customer | 4 | 0 | P2 |
| report | 50181 | STBU Report Paperone | 0 | 6 | P2 |
| report | 50182 | Shipment Status | 7 | 0 | P2 |
| report | 50184 | Rekap Pnjualn&Pnrimaan Piutang | 2 | 0 | P2 |
| report | 50186 | Tanda Terima Gudang (Dev) | 2 | 1 | P2 |
| report | 50187 | Dept-Sum. Aging Simp.2 tes | 0 | 0 | P3 |
| report | 50188 | Departemen - Sum. Aging Simp.2 | 1 | 0 | P2 |
| report | 50189 | Form Put-away List (Dev) | 1 | 0 | P2 |
| report | 50190 | Ownership - Trans. Detail | 3 | 0 | P2 |
| report | 50196 | Form Picking List (Dev) | 1 | 0 | P2 |
| report | 50198 | Packing List (Dev) Revisi | 0 | 2 | P2 |
| report | 50199 | Report Koordinator Kolektor | 0 | 0 | P3 |
| report | 50200 | Report Empty TTF | 1 | 0 | P2 |
| report | 50201 | Vendor - Summaging Simp. | 0 | 0 | P3 |
| report | 50202 | Report Kunjungan Kolektor | 0 | 0 | P3 |
| report | 50203 | Packing List (Dev) Revisi test | 0 | 2 | P2 |
| report | 50205 | Customer/Item Sales by Divisi | 0 | 4 | P2 |
| report | 50206 | Cust/Item Sales by Divisi tes | 0 | 4 | P2 |
| report | 50207 | Return Ord. Conf. IT SC | 0 | 0 | P3 |
| report | 50208 | Vendor aging simp test | 0 | 0 | P3 |
| report | 50209 | Vendor - Summaging Simp. Test | 0 | 0 | P3 |
| report | 50216 | Cust - Sum Aging Simp. 2 | 1 | 0 | P2 |
| report | 50218 | Total Volume Incoming | 1 | 2 | P2 |
| report | 50220 | Ownership Availability | 5 | 0 | P2 |
| report | 50223 | Post Batch Whse. Shipment | 3 | 1 | P2 |
| report | 50226 | Report PO (Gudang) | 3 | 0 | P2 |
| report | 50228 | Copy Doc. Pn. Brg. | 2 | 2 | P2 |
| report | 50230 | Sales - Credit Memo test | 0 | 2 | P2 |
| report | 50232 | Inv. Availability 2 | 3 | 0 | P2 |
| report | 50233 | Inv. Availability 2 test | 0 | 0 | P3 |
| report | 50234 | Inventory Valuation Owner | 5 | 4 | P1 |
| report | 50238 | DO Delivery Time | 1 | 0 | P2 |
| report | 50241 | Cust. list transaction by Div | 0 | 2 | P2 |
| report | 50243 | Standard Sales Tax Invoice New | 0 | 0 | P3 |
| report | 50248 | Cust. Remain by due date | 0 | 0 | P3 |
| report | 50250 | Bayangan Sales Invoice Barcode | 0 | 2 | P2 |
| report | 50251 | Bayangan Sales Invoice - Lama | 0 | 2 | P2 |
| report | 50252 | Bayangan Sales Inv Eng. | 0 | 2 | P2 |
| report | 50253 | Bayangan Sales Receipt | 0 | 1 | P2 |
| report | 50254 | Bayangan Sales Receipt Eng. | 0 | 1 | P2 |
| report | 50258 | Inv.w/ GCS&Serial No.List OLD | 0 | 0 | P3 |
| report | 50259 | Invoice w/ GCS&Serial No.List | 3 | 0 | P2 |
| report | 50260 | Copy Sales Ret. Document | 1 | 0 | P2 |
| report | 50261 | Packing List | 0 | 2 | P2 |
| report | 50262 | GCS & Serial No.List | 1 | 0 | P2 |
| report | 50263 | Inv. w/ GCS&Serial No.List 2 | 3 | 0 | P2 |
| report | 50264 | Trans. w/ GCS&Serial No.List | 2 | 0 | P2 |
| report | 50265 | DO w/ GCS SerialNo. List | 2 | 0 | P2 |
| report | 50266 | TWS w/ GCS SerialNo. List | 2 | 0 | P2 |
| report | 50268 | Item Avail - Avg Qty Sales | 1 | 0 | P2 |
| report | 50270 | Slsperson - Sum. Aging Simp 2 | 1 | 4 | P2 |
| report | 50271 | Inventory Availability tes | 0 | 0 | P3 |
| report | 50275 | Report check Blocked COS | 3 | 0 | P2 |
| report | 50279 | Calculation Kubikasi - WHS | 1 | 0 | P2 |
| report | 50280 | update dflt dim resource | 0 | 6 | P2 |
| report | 50281 | update Table50030 | 0 | 7 | P2 |
| report | 50282 | Update DIM VLE | 0 | 34 | P2 |
| report | 50283 | Invoice -  DO status w/ amount | 0 | 0 | P3 |
| report | 50285 | Cek Purchase Line | 0 | 6 | P2 |
| report | 50286 | Cek Dim Area SIL kosong | 0 | 5 | P2 |
| report | 50287 | Update DIM CLE | 0 | 39 | P2 |
| report | 50288 | Update DimSalesHeader | 0 | 1 | P2 |
| report | 50289 | Update Sales Header Def Dim | 0 | 0 | P3 |
| report | 50290 | Update Sales Line Dim | 0 | 0 | P3 |
| report | 50291 | Update Purchase Line Dim | 0 | 0 | P3 |
| report | 50292 | Validate Bin Content | 0 | 0 | P3 |
| report | 50293 | Update Def Dim Obal AR | 0 | 0 | P3 |
| report | 50294 | List PO yg sudah di approve | 0 | 0 | P3 |
| report | 50295 | PUrchase Script | 0 | 4 | P2 |
| report | 50296 | Print STBU | 0 | 1 | P2 |
| report | 50297 | Cek Item UOM dobel | 0 | 2 | P2 |
| report | 50298 | Update Sales Journal | 0 | 1 | P2 |
| report | 50299 | Update Item Lot No | 0 | 1 | P2 |
| report | 50300 | STBU Report | 3 | 0 | P2 |
| report | 50301 | Update Dimension Sales Invoice | 0 | 4 | P2 |
| report | 50302 | Upd Dim Sales Invoice TFR | 0 | 6 | P2 |
| report | 50303 | Update DIM CLE FDR | 0 | 29 | P2 |
| report | 50304 | Update DIM CLE FDR2 | 0 | 39 | P2 |
| report | 50305 | Report Delivery Order Barcode | 0 | 0 | P3 |
| report | 50306 | Transfer Shipment Barcode | 0 | 0 | P3 |
| report | 50307 | Print STBU Barcode | 0 | 1 | P2 |
| report | 50308 | Vendor - Order Detail test2 | 0 | 0 | P3 |
| report | 50309 | Upd Dim Sales Invoice TFR Othe | 0 | 6 | P2 |
| report | 50310 | Copy Proforma Sales Document | 1 | 0 | P2 |
| report | 50319 | Purchasing/Warehouse - Excel | 1 | 0 | P2 |
| report | 50320 | Hasil Penjualan Sales AFR | 0 | 7 | P2 |
| report | 50321 | Report Delivery Order PrintMod | 0 | 0 | P3 |
| report | 50322 | Report DO Non BarcodePrintMod | 0 | 0 | P3 |
| report | 50323 | Report Kubikasi | 1 | 0 | P2 |
| report | 50339 | Create SerInv AGC | 0 | 0 | P3 |
| report | 50340 | Invoice w/ DO status List | 2 | 0 | P2 |
| report | 50341 | Item Age Composition Qty&Value | 2 | 0 | P2 |
| report | 50342 | Sales&Gross Margin Salesperson | 2 | 6 | P2 |
| report | 50343 | script update transfer line | 0 | 2 | P2 |
| report | 50344 | Customer/Item Sales_ | 0 | 8 | P2 |
| report | 50345 | Hasil Penjualan gue | 0 | 0 | P3 |
| report | 50346 | Hasil Penjualan Backup | 0 | 0 | P3 |
| report | 50347 | Daily Sales Report #1 Modify_ | 0 | 0 | P3 |
| report | 50348 | Daily Sales Report #2 Modify_ | 0 | 0 | P3 |
| report | 50349 | Update Bin Content - Rplnsh | 0 | 0 | P3 |
| report | 50350 | Proforma Invoice | 0 | 0 | P3 |
| report | 50351 | Proforma Invoice Receipt | 0 | 1 | P2 |
| report | 50352 | Cash Flow Trend | 1 | 0 | P2 |
| report | 50353 | Sales Charge Matrix | 2 | 2 | P2 |
| report | 50354 | Sales Insentif Matrix | 2 | 2 | P2 |
| report | 50355 | P2B List Detail to Excel | 5 | 0 | P2 |
| report | 50356 | Cust - Summary Aging Simp. 2 | 2 | 0 | P2 |
| report | 50357 | Proforma Invoice Belum Lunas | 1 | 0 | P2 |
| report | 50358 | Softcopy Invoice | 0 | 2 | P2 |
| report | 50359 | Fixed Asset | 2 | 0 | P2 |
| report | 50370 | Item Age Composition - Val tes | 0 | 0 | P3 |
| report | 50371 | Delivery Order Detail | 2 | 0 | P2 |
| report | 50372 | Surat Penagihan Piutang | 2 | 0 | P2 |
| report | 50373 | Loan / Transfer Warehouse Test | 0 | 0 | P3 |
| report | 50374 | Inv Valuation Acc Test BNY | 0 | 0 | P3 |
| report | 50375 | Inventory Valuation 3 - bkOld | 0 | 0 | P3 |
| report | 50376 | Inventory Valuation Acc Whs | 2 | 0 | P2 |
| report | 50378 | Report COS Open Expected | 2 | 0 | P2 |
| report | 50379 | Cash Flow 2 | 1 | 3 | P2 |
| report | 50380 | Purch. Inv. VS CN Detail Excel | 3 | 0 | P2 |
| report | 50381 | Daily Sales Report #1 New | 4 | 0 | P2 |
| report | 50382 | Daily Sales Report #2 New | 4 | 0 | P2 |
| report | 50383 | New Cash Flow | 2 | 2 | P2 |
| report | 50384 | New Cash Flow 2 | 3 | 2 | P2 |
| report | 50385 | Hasil Penjualan AFR | 1 | 0 | P2 |
| report | 50386 | Hasil Penjualan Salesman AFR | 0 | 7 | P2 |
| report | 50387 | Hasil Penjualan Salesman2AFR | 0 | 2 | P2 |
| report | 50388 | Nota Retur | 0 | 0 | P3 |
| report | 50389 | Outstanding Loan Aging II | 2 | 0 | P2 |
| report | 50390 | Nota Retur RPO | 0 | 1 | P2 |
| report | 50391 | Sales Invoice Test | 0 | 1 | P2 |
| report | 50392 | Sales Invoice No Barcode Test | 0 | 1 | P2 |
| report | 50393 | Softcopy Invoice Test | 0 | 1 | P2 |
| report | 50394 | Sales Invoice Lama | 0 | 1 | P2 |
| report | 50398 | Nota Retur RPO CR | 0 | 1 | P2 |
| report | 50399 | Inv & CN List Detail Excel New | 1 | 0 | P2 |
| table | 50000 | Item Group Total Buffer | 14 | 0 | P2 |
| table | 50001 | TTF Line | 4 | 1 | P2 |
| table | 50002 | Stamp Duty Setup | 1 | 0 | P2 |
| table | 50003 | Proforma Inv. Header | 26 | 8 | P1 |
| table | 50004 | Proforma Inv. Line | 17 | 4 | P1 |
| table | 50005 | Daily Report Sales Row | 0 | 0 | P3 |
| table | 50006 | Sales Department Buffer | 2 | 0 | P2 |
| table | 50007 | Item Ledger Entry-Temp | 2 | 0 | P2 |
| table | 50008 | Post Dated Check Line | 16 | 0 | P2 |
| table | 50009 | Post Dated Check Line Archive | 6 | 0 | P2 |
| table | 50010 | External Document Line | 3 | 1 | P2 |
| table | 50011 | Category POD | 4 | 0 | P2 |
| table | 50012 | CLE Entry No | 0 | 0 | P3 |
| table | 50013 | P2B Header | 56 | 0 | P2 |
| table | 50014 | P2B Line | 26 | 0 | P2 |
| table | 50015 | Customer Address3 | 0 | 0 | P3 |
| table | 50016 | Sales Item Customer Register | 3 | 0 | P2 |
| table | 50017 | P2B Item | 7 | 0 | P2 |
| table | 50018 | VLE Entry No | 0 | 0 | P3 |
| table | 50019 | Invoice Address3 | 0 | 0 | P3 |
| table | 50020 | Purchase Order Complete | 0 | 0 | P3 |
| table | 50021 | Kunjungan Kolektor | 0 | 0 | P3 |
| table | 50022 | KPC Zone | 5 | 0 | P2 |
| table | 50023 | All_Purpose_Table | 42 | 0 | P2 |
| table | 50024 | Temp Table Latest Dimensions | 1 | 0 | P2 |
| table | 50025 | Packing List Header | 29 | 11 | P1 |
| table | 50026 | Packing List Line | 17 | 12 | P1 |
| table | 50027 | Gen. Jnl. Line Comment Line | 4 | 0 | P2 |
| table | 50028 | G/L Entry Comment Line | 1 | 0 | P2 |
| table | 50029 | Data Sales Journal | 1 | 0 | P2 |
| table | 50030 | Cek Dim Prod Group Salah | 4 | 0 | P2 |
| table | 50031 | Penerimaan Barang Header | 22 | 6 | P1 |
| table | 50032 | Penerimaan Barang Line | 30 | 10 | P1 |
| table | 50033 | Penerimaan Barang Application | 14 | 0 | P2 |
| table | 50034 | Buffer | 0 | 0 | P3 |
| table | 50035 | Ownership Ledger Entry | 12 | 0 | P2 |
| table | 50036 | Ownership Journal Batch | 7 | 0 | P2 |
| table | 50037 | Ownership Transfer | 11 | 0 | P2 |
| table | 50038 | vw_Inv_StockTake | 0 | 0 | P3 |
| table | 50039 | GCS Serial No. | 9 | 0 | P2 |
| table | 50040 | Invoice - Shipment Table | 0 | 0 | P3 |
| table | 50041 | Urutan Approval | 3 | 0 | P2 |
| table | 50042 | Matrix Lead Time | 0 | 0 | P3 |
| table | 50043 | Bayangan Sales Invoice Header | 21 | 2 | P1 |
| table | 50044 | Bayangan Sales Invoice Line | 14 | 2 | P1 |
| table | 50045 | STBU Header | 19 | 5 | P1 |
| table | 50046 | Purchase Header copy | 1 | 0 | P2 |
| table | 50047 | Table from HH | 0 | 0 | P3 |
| table | 50048 | Kendaraan | 8 | 0 | P2 |
| table | 50049 | Handheld Login | 2 | 0 | P2 |
| table | 50050 | STBU Line | 17 | 1 | P1 |
| table | 50051 | P2B Location & Ownership | 7 | 0 | P2 |
| table | 50052 | P2B Setup | 4 | 0 | P2 |
| table | 50053 | P2B Journal Batch Name Setup | 1 | 0 | P2 |
| table | 50054 | P2B Approval Log | 11 | 0 | P2 |
| table | 50055 | P2B Workflow Setup Header | 5 | 0 | P2 |
| table | 50056 | P2B Workflow Setup Line | 8 | 0 | P2 |
| table | 50057 | P2B MEX Approval Setup | 2 | 0 | P2 |
| table | 50058 | Eliminated Setup Analys. View | 4 | 0 | P2 |
| table | 50059 | SalesOrder | 0 | 0 | P3 |
| table | 50060 | Proforma Invoice Header | 6 | 8 | P1 |
| table | 50061 | Proforma Invoice Line | 3 | 2 | P2 |
| table | 50062 | Setup RC | 0 | 0 | P3 |
| table | 50063 | Setting Blocked Stocktake | 4 | 0 | P2 |
| table | 50064 | Karton | 4 | 0 | P2 |
| table | 50065 | BI Report Setup New | 0 | 0 | P3 |
| table | 50066 | Daily Report Sales | 0 | 0 | P3 |
| table | 50067 | Outstanding Loan | 1 | 0 | P2 |
| table | 50068 | BI Report Setup-old | 0 | 0 | P3 |
| table | 50069 | Customer Vendor Reference | 0 | 0 | P3 |
| table | 50070 | tets | 0 | 0 | P3 |
| table | 50071 | General Dimension | 0 | 0 | P3 |
| table | 50072 | Temp Table Item | 0 | 0 | P3 |
| table | 50073 | Reffcode DJP Mapping | 2 | 0 | P2 |
| table | 50074 | Inventory Checking Header | 1 | 0 | P2 |
| table | 50075 | Inventory Checking Item | 0 | 0 | P3 |
| table | 50076 | Brand | 4 | 0 | P2 |
| table | 50077 | Temp Item Avg Cost | 0 | 0 | P3 |
| xmlport | 50000 | Export/Import Default Dim | 0 | 0 | P3 |
| xmlport | 50001 | Import Mapping Reffcode DJP | 2 | 1 | P2 |
| xmlport | 50002 | Import Mapping Reffcode Resrc | 1 | 1 | P2 |
| xmlport | 50004 | Sales line Export | 1 | 0 | P2 |
| xmlport | 50007 | Import Sales Line ESAM | 1 | 9 | P2 |
| xmlport | 50008 | Import Sales Line ESAM Danamon | 1 | 11 | P2 |
| xmlport | 50009 | Import Sales Line Service Div5 | 1 | 9 | P2 |
| xmlport | 50010 | Import Tax Invoice No | 1 | 1 | P2 |
| xmlport | 50015 | Import GCS Serial No. | 1 | 2 | P2 |
| xmlport | 50016 | Import Sell Out rebat | 2 | 2 | P2 |
| xmlport | 50020 | Import Sales Line ESAM-2 | 0 | 9 | P2 |
| xmlport | 50027 | Import Sales Line Div1 | 1 | 6 | P2 |
| xmlport | 50051 | Import PO from COS eSAM MASNIT | 3 | 2 | P2 |
| xmlport | 50052 | Import PO from Vendor | 1 | 3 | P2 |
| xmlport | 50053 | Import SO From Potensa | 1 | 3 | P2 |
| xmlport | 50054 | Import Journal Line DPay | 0 | 1 | P2 |
| xmlport | 50056 | Import Gen. Journal Line | 1 | 1 | P2 |
| xmlport | 50057 | Import SO DTSM | 1 | 4 | P2 |
| xmlport | 50058 | Import TWS | 1 | 1 | P2 |
| xmlport | 50080 | export cle | 0 | 0 | P3 |
| xmlport | 50081 | export gl | 0 | 0 | P3 |
| xmlport | 50082 | export vle | 0 | 0 | P3 |
| xmlport | 50098 | DMS Universal XMLport | 0 | 8 | P2 |
