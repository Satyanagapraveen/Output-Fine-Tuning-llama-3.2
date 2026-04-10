import json
import os

null = None

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)

# The strict instruction we give the model for every single document
INSTRUCTION = "Extract all fields as JSON. No explanation, no markdown, no code fences."

# Drop your AI-generated data in here. 
# I have pre-loaded the two examples we just verified so you don't lose them.
raw_data = [
    {
        "input_text": """Expert Consulting
============================================================
INVOICE
Invoice Number: INV-4346-1
Date: May 07, 2024
Due Date: June 21, 2024

LINE ITEMS:
------------------------------------------------------------
Quality Assurance - 27 hours
  Quantity: 76
  Unit Price: 483.19 GBP
Implementation Services - 88 hours
  Quantity: 88
  Unit Price: 429.77 GBP
Electronic Components
  Quantity: 19
  Unit Price: 727.86 GBP
Software Development - 81 hours
  Quantity: 28
  Unit Price: 384.31 GBP
____________________________________________________________
Subtotal: 99132.22 GBP
TOTAL: 99132.22 GBP""",
        
        "output_json": {
            "vendor": "Expert Consulting",
            "invoice_number": "INV-4346-1",
            "date": "2024-05-07",
            "due_date": "2024-06-21",
            "currency": "GBP",
            "subtotal": 99132.22,
            "tax": None,
            "total": 99132.22,
            "line_items": [
                {"description": "Quality Assurance - 27 hours", "quantity": 76.0, "unit_price": 483.19},
                {"description": "Implementation Services - 88 hours", "quantity": 88.0, "unit_price": 429.77},
                {"description": "Electronic Components", "quantity": 19.0, "unit_price": 727.86},
                {"description": "Software Development - 81 hours", "quantity": 28.0, "unit_price": 384.31}
            ]
        }
    },
    {
        "input_text": """PURCHASE ORDER
============================================================
Buyer: Industrial Solutions
Supplier: Expert Parts Co
PO Number: PO-3485-1
Date: April 10, 2024
Delivery Date: May 10, 2024

ITEMS:
------------------------------------------------------------
Packaging Materials - Batch 1
  Quantity: 64
  Unit Price: 438.75 GBP
____________________________________________________________
TOTAL: 28080.0 GBP""",
        
        "output_json": {
            "buyer": "Industrial Solutions",
            "supplier": "Expert Parts Co",
            "po_number": "PO-3485-1",
            "date": "2024-04-10",
            "delivery_date": "2024-05-10",
            "currency": "GBP",
            "total": 28080.0,
            "items": [
                {"item_name": "Packaging Materials - Batch 1", "quantity": 64.0, "unit_price": 438.75}
            ]
        }
      },
    # ADD YOUR REMAINING AI-GENERATED EXAMPLES HERE EXACTLY LIKE ABOVE
     {
      "file": "data/raw_documents/invoices/inv_002.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-2828-2",
        "date": "2024-03-31",
        "due_date": "2024-05-15",
        "currency": "JPY",
        "subtotal": 49864.93,
        "tax": 3989.19,
        "total": 53854.12,
        "line_items": [
          {
            "description": "System Integration - 24 hours",
            "quantity": 50,
            "unit_price": 447.89
          },
          {
            "description": "Technical Support - 79 hours",
            "quantity": 90,
            "unit_price": 51.95
          },
          {
            "description": "Safety Equipment",
            "quantity": 49,
            "unit_price": 275.59
          },
          {
            "description": "Maintenance Services - 88 hours",
            "quantity": 36,
            "unit_price": 132.92
          },
          {
            "description": "Technical Support - 77 hours",
            "quantity": 82,
            "unit_price": 54.95
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_003.txt",
      "ground_truth": {
        "vendor": "Precision Engineering",
        "invoice_number": "INV-4535-3",
        "date": "2024-07-31",
        "due_date": null,
        "currency": "GBP",
        "subtotal": 54419.5,
        "tax": 9795.51,
        "total": 64215.01,
        "line_items": [
          {
            "description": "Software Development - 49 hours",
            "quantity": 59,
            "unit_price": 494.72
          },
          {
            "description": "Manufactured Parts",
            "quantity": 2,
            "unit_price": 856.53
          },
          {
            "description": "Safety Equipment",
            "quantity": 46,
            "unit_price": 511.26
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_004.txt",
      "ground_truth": {
        "vendor": "Professional Services Inc",
        "invoice_number": "INV-2350-4",
        "date": "2024-10-22",
        "due_date": "2024-12-21",
        "currency": "GBP",
        "subtotal": 9348.22,
        "tax": null,
        "total": 9348.22,
        "line_items": [
          {
            "description": "Assembly Materials",
            "quantity": 49,
            "unit_price": 190.78
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_005.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-5533-5",
        "date": "2024-04-17",
        "due_date": null,
        "currency": "JPY",
        "subtotal": 40676.6,
        "tax": null,
        "total": 40676.6,
        "line_items": [
          {
            "description": "Electronic Components",
            "quantity": 16,
            "unit_price": 53.55
          },
          {
            "description": "Technical Support - 30 hours",
            "quantity": 93,
            "unit_price": 375.48
          },
          {
            "description": "Quality Assurance - 39 hours",
            "quantity": 16,
            "unit_price": 306.26
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_006.txt",
      "ground_truth": {
        "vendor": "Enterprise Systems",
        "invoice_number": "INV-1389-6",
        "date": "2024-04-28",
        "due_date": null,
        "currency": "JPY",
        "subtotal": 83072.68,
        "tax": 8307.27,
        "total": 91379.95,
        "line_items": [
          {
            "description": "Software Development - 31 hours",
            "quantity": 95,
            "unit_price": 435.18
          },
          {
            "description": "Industrial Equipment",
            "quantity": 17,
            "unit_price": 844.13
          },
          {
            "description": "Manufactured Parts",
            "quantity": 36,
            "unit_price": 81.87
          },
          {
            "description": "Industrial Equipment",
            "quantity": 10,
            "unit_price": 195.91
          },
          {
            "description": "Testing Equipment",
            "quantity": 43,
            "unit_price": 522.65
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_007.txt",
      "ground_truth": {
        "vendor": "Quality Components Ltd",
        "invoice_number": "INV-9555-7",
        "date": "2024-02-02",
        "due_date": "2024-04-02",
        "currency": "USD",
        "subtotal": 48534.28,
        "tax": 3882.74,
        "total": 52417.02,
        "line_items": [
          {
            "description": "System Integration - 1 hours",
            "quantity": 66,
            "unit_price": 51.04
          },
          {
            "description": "Technical Support - 7 hours",
            "quantity": 74,
            "unit_price": 386.6
          },
          {
            "description": "Quality Assurance - 80 hours",
            "quantity": 32,
            "unit_price": 223.83
          },
          {
            "description": "Technical Support - 74 hours",
            "quantity": 22,
            "unit_price": 278.69
          },
          {
            "description": "Software Development - 83 hours",
            "quantity": 10,
            "unit_price": 326.35
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_008.txt",
      "ground_truth": {
        "vendor": "Precision Engineering",
        "invoice_number": "INV-1605-8",
        "date": "2024-03-14",
        "due_date": "2024-04-13",
        "currency": "EUR",
        "subtotal": 78942.61,
        "tax": 9473.11,
        "total": 88415.72,
        "line_items": [
          {
            "description": "Office Equipment",
            "quantity": 39,
            "unit_price": 904.06
          },
          {
            "description": "Office Equipment",
            "quantity": 19,
            "unit_price": 611.46
          },
          {
            "description": "Electronic Components",
            "quantity": 32,
            "unit_price": 860.47
          },
          {
            "description": "Packaging Materials",
            "quantity": 7,
            "unit_price": 577.53
          },
          {
            "description": "Industrial Equipment",
            "quantity": 1,
            "unit_price": 488.78
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_009.txt",
      "ground_truth": {
        "vendor": "Global Supplies Ltd",
        "invoice_number": "INV-8454-9",
        "date": "2024-02-01",
        "due_date": null,
        "currency": "AUD",
        "subtotal": 76572.3,
        "tax": 13783.01,
        "total": 90355.31,
        "line_items": [
          {
            "description": "Manufactured Parts",
            "quantity": 11,
            "unit_price": 682.92
          },
          {
            "description": "Assembly Materials",
            "quantity": 30,
            "unit_price": 683.35
          },
          {
            "description": "Electronic Components",
            "quantity": 49,
            "unit_price": 751.04
          },
          {
            "description": "Quality Assurance - 91 hours",
            "quantity": 38,
            "unit_price": 309.44
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_010.txt",
      "ground_truth": {
        "vendor": "Advanced Logistics",
        "invoice_number": "INV-1184-10",
        "date": "2024-07-03",
        "due_date": "2024-08-02",
        "currency": "JPY",
        "subtotal": 2715.57,
        "tax": 325.87,
        "total": 3041.44,
        "line_items": [
          {
            "description": "Packaging Materials",
            "quantity": 9,
            "unit_price": 301.73
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_011.txt",
      "ground_truth": {
        "vendor": "Quality Components Ltd",
        "invoice_number": "INV-7781-11",
        "date": "2024-09-17",
        "due_date": "2024-11-01",
        "currency": "EUR",
        "subtotal": 23.85,
        "tax": null,
        "total": 23.85,
        "line_items": [
          {
            "description": "Safety Equipment",
            "quantity": 1,
            "unit_price": 23.85
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_012.txt",
      "ground_truth": {
        "vendor": "Smart Manufacturing",
        "invoice_number": "INV-6438-12",
        "date": "2024-05-04",
        "due_date": null,
        "currency": "AUD",
        "subtotal": 40236.64,
        "tax": 6035.5,
        "total": 46272.14,
        "line_items": [
          {
            "description": "Packaging Materials",
            "quantity": 14,
            "unit_price": 957.92
          },
          {
            "description": "Office Equipment",
            "quantity": 2,
            "unit_price": 891.96
          },
          {
            "description": "Packaging Materials",
            "quantity": 21,
            "unit_price": 347.26
          },
          {
            "description": "Assembly Materials",
            "quantity": 27,
            "unit_price": 552.5
          },
          {
            "description": "Packaging Materials",
            "quantity": 12,
            "unit_price": 235.99
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_013.txt",
      "ground_truth": {
        "vendor": "Integrated Systems",
        "invoice_number": "INV-9303-13",
        "date": "2024-01-17",
        "due_date": "2024-03-02",
        "currency": "USD",
        "subtotal": 51807.01,
        "tax": 5180.7,
        "total": 56987.71,
        "line_items": [
          {
            "description": "Safety Equipment",
            "quantity": 21,
            "unit_price": 992.37
          },
          {
            "description": "Raw Materials",
            "quantity": 23,
            "unit_price": 415.54
          },
          {
            "description": "Testing Equipment",
            "quantity": 10,
            "unit_price": 875.31
          },
          {
            "description": "Project Management - 10 hours",
            "quantity": 6,
            "unit_price": 254.67
          },
          {
            "description": "Project Management - 35 hours",
            "quantity": 67,
            "unit_price": 166.1
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_014.txt",
      "ground_truth": {
        "vendor": "Industrial Solutions",
        "invoice_number": "INV-1949-14",
        "date": "2024-08-03",
        "due_date": null,
        "currency": "INR",
        "subtotal": 24864.54,
        "tax": 2983.74,
        "total": 27848.28,
        "line_items": [
          {
            "description": "Raw Materials",
            "quantity": 19,
            "unit_price": 859.34
          },
          {
            "description": "Manufactured Parts",
            "quantity": 47,
            "unit_price": 181.64
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_015.txt",
      "ground_truth": {
        "vendor": "Industrial Solutions",
        "invoice_number": "INV-2905-15",
        "date": "2024-08-11",
        "due_date": "2024-10-10",
        "currency": "GBP",
        "subtotal": 13357.23,
        "tax": 2003.58,
        "total": 15360.81,
        "line_items": [
          {
            "description": "Shipping Supplies",
            "quantity": 3,
            "unit_price": 180.66
          },
          {
            "description": "Software Development - 48 hours",
            "quantity": 54,
            "unit_price": 164.75
          },
          {
            "description": "Assembly Materials",
            "quantity": 19,
            "unit_price": 206.25
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_016.txt",
      "ground_truth": {
        "vendor": "TechFlow Solutions",
        "invoice_number": "INV-7711-16",
        "date": "2024-10-04",
        "due_date": "2024-11-18",
        "currency": "INR",
        "subtotal": 84069.18,
        "tax": null,
        "total": 84069.18,
        "line_items": [
          {
            "description": "Office Equipment",
            "quantity": 1,
            "unit_price": 401.74
          },
          {
            "description": "Implementation Services - 99 hours",
            "quantity": 55,
            "unit_price": 400.84
          },
          {
            "description": "Testing Equipment",
            "quantity": 44,
            "unit_price": 638.06
          },
          {
            "description": "Raw Materials",
            "quantity": 35,
            "unit_price": 914.52
          },
          {
            "description": "Shipping Supplies",
            "quantity": 8,
            "unit_price": 192.3
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_017.txt",
      "ground_truth": {
        "vendor": "Digital Services Co",
        "invoice_number": "INV-3527-17",
        "date": "2024-03-30",
        "due_date": "2024-05-14",
        "currency": "GBP",
        "subtotal": 54335.97,
        "tax": null,
        "total": 54335.97,
        "line_items": [
          {
            "description": "Safety Equipment",
            "quantity": 33,
            "unit_price": 719.38
          },
          {
            "description": "Raw Materials",
            "quantity": 32,
            "unit_price": 15.73
          },
          {
            "description": "Office Equipment",
            "quantity": 21,
            "unit_price": 869.35
          },
          {
            "description": "Consulting Services - 26 hours",
            "quantity": 28,
            "unit_price": 422.74
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_018.txt",
      "ground_truth": {
        "vendor": "Precision Engineering",
        "invoice_number": "INV-9945-18",
        "date": "2024-01-10",
        "due_date": null,
        "currency": "EUR",
        "subtotal": 888.26,
        "tax": 159.89,
        "total": 1048.15,
        "line_items": [
          {
            "description": "Manufactured Parts",
            "quantity": 2,
            "unit_price": 444.13
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_019.txt",
      "ground_truth": {
        "vendor": "Industrial Solutions",
        "invoice_number": "INV-6585-19",
        "date": "2024-10-14",
        "due_date": "2024-12-13",
        "currency": "AUD",
        "subtotal": 33503.9,
        "tax": null,
        "total": 33503.9,
        "line_items": [
          {
            "description": "Industrial Equipment",
            "quantity": 46,
            "unit_price": 514.28
          },
          {
            "description": "Software Development - 79 hours",
            "quantity": 11,
            "unit_price": 116.37
          },
          {
            "description": "Industrial Equipment",
            "quantity": 41,
            "unit_price": 208.95
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_020.txt",
      "ground_truth": {
        "vendor": "Smart Manufacturing",
        "invoice_number": "INV-1044-20",
        "date": "2024-01-09",
        "due_date": null,
        "currency": "GBP",
        "subtotal": 88087.02,
        "tax": 7046.96,
        "total": 95133.98,
        "line_items": [
          {
            "description": "Testing Equipment",
            "quantity": 25,
            "unit_price": 758.22
          },
          {
            "description": "System Integration - 98 hours",
            "quantity": 87,
            "unit_price": 398.97
          },
          {
            "description": "Assembly Materials",
            "quantity": 14,
            "unit_price": 831.32
          },
          {
            "description": "Shipping Supplies",
            "quantity": 23,
            "unit_price": 990.55
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_021.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-5717-21",
        "date": "2024-05-06",
        "due_date": "2024-06-20",
        "currency": "INR",
        "subtotal": 8569.68,
        "tax": null,
        "total": 8569.68,
        "line_items": [
          {
            "description": "Packaging Materials",
            "quantity": 12,
            "unit_price": 714.14
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_022.txt",
      "ground_truth": {
        "vendor": "Advanced Logistics",
        "invoice_number": "INV-8012-22",
        "date": "2024-04-19",
        "due_date": null,
        "currency": "CAD",
        "subtotal": 40104.45,
        "tax": null,
        "total": 40104.45,
        "line_items": [
          {
            "description": "Training Programs - 49 hours",
            "quantity": 5,
            "unit_price": 376.41
          },
          {
            "description": "Implementation Services - 49 hours",
            "quantity": 80,
            "unit_price": 477.78
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_023.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-9581-23",
        "date": "2024-01-06",
        "due_date": null,
        "currency": "JPY",
        "subtotal": 33226.13,
        "tax": 1661.31,
        "total": 34887.44,
        "line_items": [
          {
            "description": "Raw Materials",
            "quantity": 22,
            "unit_price": 216.91
          },
          {
            "description": "Safety Equipment",
            "quantity": 6,
            "unit_price": 103.06
          },
          {
            "description": "Manufactured Parts",
            "quantity": 47,
            "unit_price": 592.25
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_024.txt",
      "ground_truth": {
        "vendor": "Innovation Labs Inc",
        "invoice_number": "INV-7942-24",
        "date": "2024-12-18",
        "due_date": null,
        "currency": "EUR",
        "subtotal": 37049.78,
        "tax": 4445.97,
        "total": 41495.75,
        "line_items": [
          {
            "description": "Assembly Materials",
            "quantity": 46,
            "unit_price": 805.43
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_025.txt",
      "ground_truth": {
        "vendor": "Advanced Logistics",
        "invoice_number": "INV-3990-25",
        "date": "2024-02-15",
        "due_date": "2024-03-31",
        "currency": "CAD",
        "subtotal": 46188.5,
        "tax": 6928.27,
        "total": 53116.77,
        "line_items": [
          {
            "description": "Training Programs - 77 hours",
            "quantity": 100,
            "unit_price": 449.13
          },
          {
            "description": "Implementation Services - 24 hours",
            "quantity": 25,
            "unit_price": 51.02
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_026.txt",
      "ground_truth": {
        "vendor": "Global Trade Ltd",
        "invoice_number": "INV-8557-26",
        "date": "2024-10-07",
        "due_date": "2024-11-21",
        "currency": "JPY",
        "subtotal": 62372.61,
        "tax": null,
        "total": 62372.61,
        "line_items": [
          {
            "description": "Software Development - 1 hours",
            "quantity": 18,
            "unit_price": 181.59
          },
          {
            "description": "Office Equipment",
            "quantity": 43,
            "unit_price": 711.08
          },
          {
            "description": "Office Equipment",
            "quantity": 35,
            "unit_price": 526.1
          },
          {
            "description": "Electronic Components",
            "quantity": 15,
            "unit_price": 674.27
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_027.txt",
      "ground_truth": {
        "vendor": "Expert Consulting",
        "invoice_number": "INV-4488-27",
        "date": "2024-06-28",
        "due_date": "2024-08-12",
        "currency": "GBP",
        "subtotal": 18860.07,
        "tax": null,
        "total": 18860.07,
        "line_items": [
          {
            "description": "Manufactured Parts",
            "quantity": 26,
            "unit_price": 494.02
          },
          {
            "description": "Safety Equipment",
            "quantity": 27,
            "unit_price": 98.25
          },
          {
            "description": "Testing Equipment",
            "quantity": 40,
            "unit_price": 84.07
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_028.txt",
      "ground_truth": {
        "vendor": "Modern Industries",
        "invoice_number": "INV-5147-28",
        "date": "2024-05-10",
        "due_date": "2024-07-09",
        "currency": "USD",
        "subtotal": 57020.1,
        "tax": 10263.62,
        "total": 67283.72,
        "line_items": [
          {
            "description": "Office Equipment",
            "quantity": 36,
            "unit_price": 661.3
          },
          {
            "description": "Maintenance Services - 95 hours",
            "quantity": 78,
            "unit_price": 88.27
          },
          {
            "description": "Office Equipment",
            "quantity": 36,
            "unit_price": 731.34
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_029.txt",
      "ground_truth": {
        "vendor": "Precision Engineering",
        "invoice_number": "INV-3183-29",
        "date": "2024-10-06",
        "due_date": "2024-11-20",
        "currency": "EUR",
        "subtotal": 72501.88,
        "tax": 8700.23,
        "total": 81202.11,
        "line_items": [
          {
            "description": "System Integration - 36 hours",
            "quantity": 87,
            "unit_price": 300.49
          },
          {
            "description": "Office Equipment",
            "quantity": 35,
            "unit_price": 571.05
          },
          {
            "description": "Design Services - 11 hours",
            "quantity": 70,
            "unit_price": 376.75
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_030.txt",
      "ground_truth": {
        "vendor": "Professional Services Inc",
        "invoice_number": "INV-2759-30",
        "date": "2024-09-25",
        "due_date": "2024-10-25",
        "currency": "INR",
        "subtotal": 24864.17,
        "tax": 2983.7,
        "total": 27847.87,
        "line_items": [
          {
            "description": "Industrial Equipment",
            "quantity": 31,
            "unit_price": 802.07
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_031.txt",
      "ground_truth": {
        "vendor": "Quality Components Ltd",
        "invoice_number": "INV-5742-31",
        "date": "2024-01-17",
        "due_date": "2024-02-16",
        "currency": "EUR",
        "subtotal": 110424.63,
        "tax": null,
        "total": 110424.63,
        "line_items": [
          {
            "description": "Project Management - 90 hours",
            "quantity": 73,
            "unit_price": 487.73
          },
          {
            "description": "Quality Assurance - 63 hours",
            "quantity": 82,
            "unit_price": 421.29
          },
          {
            "description": "Consulting Services - 100 hours",
            "quantity": 60,
            "unit_price": 498.5
          },
          {
            "description": "Safety Equipment",
            "quantity": 8,
            "unit_price": 121.07
          },
          {
            "description": "Technical Support - 63 hours",
            "quantity": 100,
            "unit_price": 93.96
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_032.txt",
      "ground_truth": {
        "vendor": "Advanced Logistics",
        "invoice_number": "INV-1750-32",
        "date": "2024-12-25",
        "due_date": null,
        "currency": "GBP",
        "subtotal": 95407.15,
        "tax": 17173.29,
        "total": 112580.44,
        "line_items": [
          {
            "description": "Software Development - 37 hours",
            "quantity": 68,
            "unit_price": 412.72
          },
          {
            "description": "Quality Assurance - 47 hours",
            "quantity": 13,
            "unit_price": 268.55
          },
          {
            "description": "Training Programs - 7 hours",
            "quantity": 86,
            "unit_price": 464.0
          },
          {
            "description": "Raw Materials",
            "quantity": 23,
            "unit_price": 144.94
          },
          {
            "description": "Project Management - 28 hours",
            "quantity": 54,
            "unit_price": 381.73
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_033.txt",
      "ground_truth": {
        "vendor": "Modern Industries",
        "invoice_number": "INV-7043-33",
        "date": "2024-09-23",
        "due_date": "2024-10-23",
        "currency": "GBP",
        "subtotal": 4196.11,
        "tax": 755.3,
        "total": 4951.41,
        "line_items": [
          {
            "description": "Safety Equipment",
            "quantity": 14,
            "unit_price": 199.46
          },
          {
            "description": "Office Equipment",
            "quantity": 5,
            "unit_price": 20.88
          },
          {
            "description": "Software Development - 11 hours",
            "quantity": 7,
            "unit_price": 185.61
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_034.txt",
      "ground_truth": {
        "vendor": "Modern Industries",
        "invoice_number": "INV-4952-34",
        "date": "2024-09-25",
        "due_date": "2024-10-25",
        "currency": "USD",
        "subtotal": 24373.56,
        "tax": null,
        "total": 24373.56,
        "line_items": [
          {
            "description": "Software Development - 47 hours",
            "quantity": 92,
            "unit_price": 264.93
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_035.txt",
      "ground_truth": {
        "vendor": "TechFlow Solutions",
        "invoice_number": "INV-5051-35",
        "date": "2024-08-21",
        "due_date": "2024-10-05",
        "currency": "EUR",
        "subtotal": 27971.13,
        "tax": 2797.11,
        "total": 30768.24,
        "line_items": [
          {
            "description": "Testing Equipment",
            "quantity": 14,
            "unit_price": 134.55
          },
          {
            "description": "Testing Equipment",
            "quantity": 31,
            "unit_price": 841.53
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_036.txt",
      "ground_truth": {
        "vendor": "Modern Industries",
        "invoice_number": "INV-8419-36",
        "date": "2024-06-17",
        "due_date": "2024-08-01",
        "currency": "USD",
        "subtotal": 32947.6,
        "tax": 1647.38,
        "total": 34594.98,
        "line_items": [
          {
            "description": "System Integration - 50 hours",
            "quantity": 53,
            "unit_price": 245.08
          },
          {
            "description": "Manufactured Parts",
            "quantity": 23,
            "unit_price": 126.61
          },
          {
            "description": "Safety Equipment",
            "quantity": 21,
            "unit_price": 811.73
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_037.txt",
      "ground_truth": {
        "vendor": "Digital Services Co",
        "invoice_number": "INV-1306-37",
        "date": "2024-10-19",
        "due_date": null,
        "currency": "JPY",
        "subtotal": 82289.69,
        "tax": 12343.45,
        "total": 94633.14,
        "line_items": [
          {
            "description": "Manufactured Parts",
            "quantity": 38,
            "unit_price": 946.39
          },
          {
            "description": "Quality Assurance - 98 hours",
            "quantity": 90,
            "unit_price": 399.54
          },
          {
            "description": "Raw Materials",
            "quantity": 27,
            "unit_price": 384.01
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_038.txt",
      "ground_truth": {
        "vendor": "Smart Manufacturing",
        "invoice_number": "INV-1895-38",
        "date": "2024-12-07",
        "due_date": "2025-02-05",
        "currency": "GBP",
        "subtotal": 55409.23,
        "tax": 9973.66,
        "total": 65382.89,
        "line_items": [
          {
            "description": "Raw Materials",
            "quantity": 40,
            "unit_price": 503.49
          },
          {
            "description": "Technical Support - 69 hours",
            "quantity": 97,
            "unit_price": 97.67
          },
          {
            "description": "Manufactured Parts",
            "quantity": 21,
            "unit_price": 615.59
          },
          {
            "description": "Manufactured Parts",
            "quantity": 9,
            "unit_price": 262.86
          },
          {
            "description": "Design Services - 81 hours",
            "quantity": 73,
            "unit_price": 143.87
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_039.txt",
      "ground_truth": {
        "vendor": "Integrated Systems",
        "invoice_number": "INV-9748-39",
        "date": "2024-08-20",
        "due_date": "2024-10-04",
        "currency": "AUD",
        "subtotal": 21920.43,
        "tax": 2192.04,
        "total": 24112.47,
        "line_items": [
          {
            "description": "Quality Assurance - 62 hours",
            "quantity": 45,
            "unit_price": 69.4
          },
          {
            "description": "Electronic Components",
            "quantity": 3,
            "unit_price": 81.55
          },
          {
            "description": "Electronic Components",
            "quantity": 34,
            "unit_price": 545.67
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_040.txt",
      "ground_truth": {
        "vendor": "Advanced Logistics",
        "invoice_number": "INV-3023-40",
        "date": "2024-06-17",
        "due_date": null,
        "currency": "INR",
        "subtotal": 35545.39,
        "tax": 1777.27,
        "total": 37322.66,
        "line_items": [
          {
            "description": "Office Equipment",
            "quantity": 22,
            "unit_price": 748.92
          },
          {
            "description": "Consulting Services - 6 hours",
            "quantity": 37,
            "unit_price": 184.3
          },
          {
            "description": "Shipping Supplies",
            "quantity": 15,
            "unit_price": 816.67
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_041.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-1760-41",
        "date": "2024-04-17",
        "due_date": null,
        "currency": "CAD",
        "subtotal": 3091.84,
        "tax": null,
        "total": 3091.84,
        "line_items": [
          {
            "description": "Testing Equipment",
            "quantity": 6,
            "unit_price": 376.34
          },
          {
            "description": "Industrial Equipment",
            "quantity": 5,
            "unit_price": 166.76
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_042.txt",
      "ground_truth": {
        "vendor": "Enterprise Systems",
        "invoice_number": "INV-3126-42",
        "date": "2024-05-14",
        "due_date": null,
        "currency": "EUR",
        "subtotal": 38285.21,
        "tax": 3828.52,
        "total": 42113.73,
        "line_items": [
          {
            "description": "Raw Materials",
            "quantity": 14,
            "unit_price": 454.04
          },
          {
            "description": "System Integration - 5 hours",
            "quantity": 58,
            "unit_price": 297.93
          },
          {
            "description": "Design Services - 89 hours",
            "quantity": 80,
            "unit_price": 64.44
          },
          {
            "description": "Testing Equipment",
            "quantity": 13,
            "unit_price": 730.27
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_043.txt",
      "ground_truth": {
        "vendor": "Future Tech Group",
        "invoice_number": "INV-8149-43",
        "date": "2024-08-25",
        "due_date": "2024-10-09",
        "currency": "EUR",
        "subtotal": 62393.64,
        "tax": null,
        "total": 62393.64,
        "line_items": [
          {
            "description": "Packaging Materials",
            "quantity": 10,
            "unit_price": 798.39
          },
          {
            "description": "Testing Equipment",
            "quantity": 10,
            "unit_price": 434.69
          },
          {
            "description": "Industrial Equipment",
            "quantity": 48,
            "unit_price": 919.74
          },
          {
            "description": "Testing Equipment",
            "quantity": 6,
            "unit_price": 835.07
          },
          {
            "description": "Safety Equipment",
            "quantity": 10,
            "unit_price": 90.49
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_044.txt",
      "ground_truth": {
        "vendor": "Industrial Solutions",
        "invoice_number": "INV-4494-44",
        "date": "2024-03-13",
        "due_date": "2024-04-27",
        "currency": "USD",
        "subtotal": 6231.82,
        "tax": 311.59,
        "total": 6543.41,
        "line_items": [
          {
            "description": "Technical Support - 5 hours",
            "quantity": 98,
            "unit_price": 63.59
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_045.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-1697-45",
        "date": "2024-05-05",
        "due_date": "2024-06-04",
        "currency": "EUR",
        "subtotal": 14684.27,
        "tax": null,
        "total": 14684.27,
        "line_items": [
          {
            "description": "Training Programs - 86 hours",
            "quantity": 51,
            "unit_price": 85.69
          },
          {
            "description": "Raw Materials",
            "quantity": 28,
            "unit_price": 368.36
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_046.txt",
      "ground_truth": {
        "vendor": "Technology Partners",
        "invoice_number": "INV-9277-46",
        "date": "2024-11-22",
        "due_date": "2025-01-21",
        "currency": "JPY",
        "subtotal": 42826.22,
        "tax": 3426.1,
        "total": 46252.32,
        "line_items": [
          {
            "description": "Technical Support - 27 hours",
            "quantity": 5,
            "unit_price": 133.0
          },
          {
            "description": "Shipping Supplies",
            "quantity": 48,
            "unit_price": 855.48
          },
          {
            "description": "Safety Equipment",
            "quantity": 18,
            "unit_price": 61.01
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_047.txt",
      "ground_truth": {
        "vendor": "Expert Consulting",
        "invoice_number": "INV-5864-47",
        "date": "2024-09-26",
        "due_date": "2024-11-10",
        "currency": "AUD",
        "subtotal": 71908.0,
        "tax": 7190.8,
        "total": 79098.8,
        "line_items": [
          {
            "description": "Electronic Components",
            "quantity": 45,
            "unit_price": 444.6
          },
          {
            "description": "Shipping Supplies",
            "quantity": 39,
            "unit_price": 948.87
          },
          {
            "description": "Industrial Equipment",
            "quantity": 9,
            "unit_price": 322.64
          },
          {
            "description": "Shipping Supplies",
            "quantity": 11,
            "unit_price": 361.15
          },
          {
            "description": "Testing Equipment",
            "quantity": 13,
            "unit_price": 616.82
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_048.txt",
      "ground_truth": {
        "vendor": "Global Supplies Ltd",
        "invoice_number": "INV-9765-48",
        "date": "2024-05-01",
        "due_date": "2024-05-31",
        "currency": "EUR",
        "subtotal": 36679.71,
        "tax": 2934.38,
        "total": 39614.09,
        "line_items": [
          {
            "description": "Project Management - 31 hours",
            "quantity": 9,
            "unit_price": 109.11
          },
          {
            "description": "Packaging Materials",
            "quantity": 35,
            "unit_price": 30.48
          },
          {
            "description": "Packaging Materials",
            "quantity": 36,
            "unit_price": 961.97
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_049.txt",
      "ground_truth": {
        "vendor": "Integrated Systems",
        "invoice_number": "INV-3713-49",
        "date": "2024-08-17",
        "due_date": "2024-10-01",
        "currency": "INR",
        "subtotal": 62423.58,
        "tax": 4993.89,
        "total": 67417.47,
        "line_items": [
          {
            "description": "Manufactured Parts",
            "quantity": 24,
            "unit_price": 894.59
          },
          {
            "description": "Testing Equipment",
            "quantity": 41,
            "unit_price": 124.74
          },
          {
            "description": "Raw Materials",
            "quantity": 28,
            "unit_price": 629.95
          },
          {
            "description": "Packaging Materials",
            "quantity": 20,
            "unit_price": 583.39
          },
          {
            "description": "Office Equipment",
            "quantity": 22,
            "unit_price": 296.94
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/invoices/inv_050.txt",
      "ground_truth": {
        "vendor": "Modern Industries",
        "invoice_number": "INV-4834-50",
        "date": "2024-11-22",
        "due_date": "2025-01-06",
        "currency": "AUD",
        "subtotal": 98226.3,
        "tax": 11787.16,
        "total": 110013.46,
        "line_items": [
          {
            "description": "Quality Assurance - 5 hours",
            "quantity": 54,
            "unit_price": 425.87
          },
          {
            "description": "Design Services - 15 hours",
            "quantity": 85,
            "unit_price": 399.94
          },
          {
            "description": "Testing Equipment",
            "quantity": 43,
            "unit_price": 958.94
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_001.txt",
      "ground_truth": {
        "buyer": "Industrial Solutions",
        "supplier": "Expert Parts Co",
        "po_number": "PO-3485-1",
        "date": "2024-04-10",
        "delivery_date": "2024-05-10",
        "currency": "GBP",
        "total": 28080.0,
        "items": [
          {
            "item_name": "Packaging Materials - Batch 1",
            "quantity": 64,
            "unit_price": 438.75
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_002.txt",
      "ground_truth": {
        "buyer": "Industrial Solutions",
        "supplier": "Tech Components Ltd",
        "po_number": "PO-8573-2",
        "date": "2024-11-16",
        "delivery_date": null,
        "currency": "INR",
        "total": 75172.03,
        "items": [
          {
            "item_name": "Assembly Materials - Batch 1",
            "quantity": 167,
            "unit_price": 261.19
          },
          {
            "item_name": "Office Equipment - Batch 2",
            "quantity": 52,
            "unit_price": 461.39
          },
          {
            "item_name": "Assembly Materials - Batch 3",
            "quantity": 46,
            "unit_price": 164.37
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_003.txt",
      "ground_truth": {
        "buyer": "TechFlow Solutions",
        "supplier": "Trusted Manufacturers",
        "po_number": "PO-7080-3",
        "date": "2024-03-11",
        "delivery_date": "2024-04-10",
        "currency": "AUD",
        "total": 89282.86,
        "items": [
          {
            "item_name": "Shipping Supplies - Batch 1",
            "quantity": 132,
            "unit_price": 111.64
          },
          {
            "item_name": "Assembly Materials - Batch 2",
            "quantity": 157,
            "unit_price": 392.8
          },
          {
            "item_name": "Safety Equipment - Batch 3",
            "quantity": 62,
            "unit_price": 207.69
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_004.txt",
      "ground_truth": {
        "buyer": "Future Tech Group",
        "supplier": "Supply Chain Solutions",
        "po_number": "PO-2928-4",
        "date": "2024-01-07",
        "delivery_date": "2024-01-21",
        "currency": "CAD",
        "total": 125663.55,
        "items": [
          {
            "item_name": "Packaging Materials - Batch 1",
            "quantity": 177,
            "unit_price": 278.6
          },
          {
            "item_name": "Safety Equipment - Batch 2",
            "quantity": 82,
            "unit_price": 456.54
          },
          {
            "item_name": "Packaging Materials - Batch 3",
            "quantity": 117,
            "unit_price": 235.35
          },
          {
            "item_name": "Safety Equipment - Batch 4",
            "quantity": 102,
            "unit_price": 111.56
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_005.txt",
      "ground_truth": {
        "buyer": "Acme Corporation",
        "supplier": "Industrial Parts Inc",
        "po_number": "PO-1228-5",
        "date": "2024-08-08",
        "delivery_date": "2024-08-15",
        "currency": "USD",
        "total": 125712.12,
        "items": [
          {
            "item_name": "Industrial Equipment - Batch 1",
            "quantity": 24,
            "unit_price": 101.13
          },
          {
            "item_name": "Shipping Supplies - Batch 2",
            "quantity": 163,
            "unit_price": 494.26
          },
          {
            "item_name": "Assembly Materials - Batch 3",
            "quantity": 173,
            "unit_price": 246.94
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_006.txt",
      "ground_truth": {
        "buyer": "DataFlow Analytics",
        "supplier": "Tech Components Ltd",
        "po_number": "PO-5130-6",
        "date": "2024-06-12",
        "delivery_date": "2024-06-26",
        "currency": "JPY",
        "total": 52118.95,
        "items": [
          {
            "item_name": "Manufactured Parts - Batch 1",
            "quantity": 181,
            "unit_price": 287.95
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_007.txt",
      "ground_truth": {
        "buyer": "Digital Services Co",
        "supplier": "Tech Components Ltd",
        "po_number": "PO-1617-7",
        "date": "2024-12-03",
        "delivery_date": "2025-01-17",
        "currency": "JPY",
        "total": 11890.54,
        "items": [
          {
            "item_name": "Office Equipment - Batch 1",
            "quantity": 85,
            "unit_price": 90.5
          },
          {
            "item_name": "Industrial Equipment - Batch 2",
            "quantity": 94,
            "unit_price": 44.66
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_008.txt",
      "ground_truth": {
        "buyer": "Global Trade Ltd",
        "supplier": "Tech Components Ltd",
        "po_number": "PO-2975-8",
        "date": "2024-08-14",
        "delivery_date": "2024-09-28",
        "currency": "INR",
        "total": 58080.64,
        "items": [
          {
            "item_name": "Assembly Materials - Batch 1",
            "quantity": 93,
            "unit_price": 382.83
          },
          {
            "item_name": "Assembly Materials - Batch 2",
            "quantity": 83,
            "unit_price": 136.08
          },
          {
            "item_name": "Manufactured Parts - Batch 3",
            "quantity": 10,
            "unit_price": 351.9
          },
          {
            "item_name": "Office Equipment - Batch 4",
            "quantity": 37,
            "unit_price": 207.13
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_009.txt",
      "ground_truth": {
        "buyer": "Innovation Labs Inc",
        "supplier": "Trusted Manufacturers",
        "po_number": "PO-2026-9",
        "date": "2024-01-27",
        "delivery_date": "2024-02-10",
        "currency": "AUD",
        "total": 45349.89,
        "items": [
          {
            "item_name": "Safety Equipment - Batch 1",
            "quantity": 57,
            "unit_price": 465.02
          },
          {
            "item_name": "Safety Equipment - Batch 2",
            "quantity": 45,
            "unit_price": 418.75
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_010.txt",
      "ground_truth": {
        "buyer": "Smart Manufacturing",
        "supplier": "Premium Materials Inc",
        "po_number": "PO-8544-10",
        "date": "2024-02-08",
        "delivery_date": null,
        "currency": "JPY",
        "total": 97348.38,
        "items": [
          {
            "item_name": "Packaging Materials - Batch 1",
            "quantity": 177,
            "unit_price": 120.93
          },
          {
            "item_name": "Safety Equipment - Batch 2",
            "quantity": 31,
            "unit_price": 318.99
          },
          {
            "item_name": "Electronic Components - Batch 3",
            "quantity": 138,
            "unit_price": 478.66
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_011.txt",
      "ground_truth": {
        "buyer": "Industrial Solutions",
        "supplier": "Quality Assurance Co",
        "po_number": "PO-1736-11",
        "date": "2024-07-04",
        "delivery_date": null,
        "currency": "JPY",
        "total": 128720.43,
        "items": [
          {
            "item_name": "Testing Equipment - Batch 1",
            "quantity": 200,
            "unit_price": 377.81
          },
          {
            "item_name": "Manufactured Parts - Batch 2",
            "quantity": 109,
            "unit_price": 46.95
          },
          {
            "item_name": "Packaging Materials - Batch 3",
            "quantity": 31,
            "unit_price": 317.0
          },
          {
            "item_name": "Testing Equipment - Batch 4",
            "quantity": 174,
            "unit_price": 219.62
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_012.txt",
      "ground_truth": {
        "buyer": "Enterprise Systems",
        "supplier": "Industrial Parts Inc",
        "po_number": "PO-4435-12",
        "date": "2024-10-27",
        "delivery_date": "2024-11-26",
        "currency": "JPY",
        "total": 33020.56,
        "items": [
          {
            "item_name": "Safety Equipment - Batch 1",
            "quantity": 67,
            "unit_price": 198.25
          },
          {
            "item_name": "Electronic Components - Batch 2",
            "quantity": 41,
            "unit_price": 481.41
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_013.txt",
      "ground_truth": {
        "buyer": "Precision Engineering",
        "supplier": "Global Components Ltd",
        "po_number": "PO-1253-13",
        "date": "2024-02-14",
        "delivery_date": "2024-02-21",
        "currency": "EUR",
        "total": 17725.08,
        "items": [
          {
            "item_name": "Testing Equipment - Batch 1",
            "quantity": 32,
            "unit_price": 322.59
          },
          {
            "item_name": "Office Equipment - Batch 2",
            "quantity": 26,
            "unit_price": 284.7
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_014.txt",
      "ground_truth": {
        "buyer": "Smart Manufacturing",
        "supplier": "Professional Suppliers",
        "po_number": "PO-2212-14",
        "date": "2024-05-18",
        "delivery_date": "2024-05-25",
        "currency": "JPY",
        "total": 136769.4,
        "items": [
          {
            "item_name": "Manufactured Parts - Batch 1",
            "quantity": 41,
            "unit_price": 255.42
          },
          {
            "item_name": "Testing Equipment - Batch 2",
            "quantity": 120,
            "unit_price": 255.23
          },
          {
            "item_name": "Manufactured Parts - Batch 3",
            "quantity": 158,
            "unit_price": 416.76
          },
          {
            "item_name": "Electronic Components - Batch 4",
            "quantity": 75,
            "unit_price": 397.62
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_015.txt",
      "ground_truth": {
        "buyer": "Smart Manufacturing",
        "supplier": "Quality Assurance Co",
        "po_number": "PO-8482-15",
        "date": "2024-06-22",
        "delivery_date": "2024-08-06",
        "currency": "USD",
        "total": 168515.53,
        "items": [
          {
            "item_name": "Industrial Equipment - Batch 1",
            "quantity": 179,
            "unit_price": 462.49
          },
          {
            "item_name": "Electronic Components - Batch 2",
            "quantity": 133,
            "unit_price": 430.76
          },
          {
            "item_name": "Industrial Equipment - Batch 3",
            "quantity": 66,
            "unit_price": 430.89
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_016.txt",
      "ground_truth": {
        "buyer": "Professional Services Inc",
        "supplier": "Manufacturing Excellence",
        "po_number": "PO-1146-16",
        "date": "2024-07-02",
        "delivery_date": "2024-08-16",
        "currency": "AUD",
        "total": 104661.96,
        "items": [
          {
            "item_name": "Shipping Supplies - Batch 1",
            "quantity": 197,
            "unit_price": 210.51
          },
          {
            "item_name": "Office Equipment - Batch 2",
            "quantity": 57,
            "unit_price": 82.13
          },
          {
            "item_name": "Raw Materials - Batch 3",
            "quantity": 144,
            "unit_price": 406.32
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_017.txt",
      "ground_truth": {
        "buyer": "Global Trade Ltd",
        "supplier": "Expert Parts Co",
        "po_number": "PO-4282-17",
        "date": "2024-09-22",
        "delivery_date": "2024-11-06",
        "currency": "EUR",
        "total": 54973.2,
        "items": [
          {
            "item_name": "Office Equipment - Batch 1",
            "quantity": 120,
            "unit_price": 458.11
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_018.txt",
      "ground_truth": {
        "buyer": "Professional Services Inc",
        "supplier": "Professional Suppliers",
        "po_number": "PO-6126-18",
        "date": "2024-08-23",
        "delivery_date": "2024-10-07",
        "currency": "CAD",
        "total": 11945.4,
        "items": [
          {
            "item_name": "Assembly Materials - Batch 1",
            "quantity": 172,
            "unit_price": 69.45
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_019.txt",
      "ground_truth": {
        "buyer": "Modern Industries",
        "supplier": "Bulk Supply Ltd",
        "po_number": "PO-4539-19",
        "date": "2024-02-05",
        "delivery_date": "2024-03-21",
        "currency": "GBP",
        "total": 7710.1,
        "items": [
          {
            "item_name": "Raw Materials - Batch 1",
            "quantity": 125,
            "unit_price": 51.07
          },
          {
            "item_name": "Shipping Supplies - Batch 2",
            "quantity": 5,
            "unit_price": 265.27
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_020.txt",
      "ground_truth": {
        "buyer": "Modern Industries",
        "supplier": "Manufacturing Excellence",
        "po_number": "PO-2439-20",
        "date": "2024-01-13",
        "delivery_date": null,
        "currency": "CAD",
        "total": 879.3,
        "items": [
          {
            "item_name": "Packaging Materials - Batch 1",
            "quantity": 6,
            "unit_price": 146.55
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_021.txt",
      "ground_truth": {
        "buyer": "Professional Services Inc",
        "supplier": "Premium Materials Inc",
        "po_number": "PO-8611-21",
        "date": "2024-07-21",
        "delivery_date": "2024-09-04",
        "currency": "INR",
        "total": 83769.93,
        "items": [
          {
            "item_name": "Raw Materials - Batch 1",
            "quantity": 157,
            "unit_price": 65.5
          },
          {
            "item_name": "Electronic Components - Batch 2",
            "quantity": 71,
            "unit_price": 292.08
          },
          {
            "item_name": "Packaging Materials - Batch 3",
            "quantity": 125,
            "unit_price": 421.99
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_022.txt",
      "ground_truth": {
        "buyer": "Advanced Logistics",
        "supplier": "Standard Supplies Ltd",
        "po_number": "PO-9022-22",
        "date": "2024-11-20",
        "delivery_date": "2024-12-04",
        "currency": "JPY",
        "total": 58143.55,
        "items": [
          {
            "item_name": "Assembly Materials - Batch 1",
            "quantity": 171,
            "unit_price": 153.05
          },
          {
            "item_name": "Assembly Materials - Batch 2",
            "quantity": 166,
            "unit_price": 99.16
          },
          {
            "item_name": "Shipping Supplies - Batch 3",
            "quantity": 196,
            "unit_price": 79.14
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_023.txt",
      "ground_truth": {
        "buyer": "Innovation Labs Inc",
        "supplier": "Bulk Supply Ltd",
        "po_number": "PO-1471-23",
        "date": "2024-10-26",
        "delivery_date": "2024-12-10",
        "currency": "JPY",
        "total": 29667.36,
        "items": [
          {
            "item_name": "Raw Materials - Batch 1",
            "quantity": 51,
            "unit_price": 214.11
          },
          {
            "item_name": "Raw Materials - Batch 2",
            "quantity": 175,
            "unit_price": 107.13
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_024.txt",
      "ground_truth": {
        "buyer": "CloudTech Industries",
        "supplier": "Standard Supplies Ltd",
        "po_number": "PO-7784-24",
        "date": "2024-01-30",
        "delivery_date": null,
        "currency": "USD",
        "total": 7379.76,
        "items": [
          {
            "item_name": "Manufactured Parts - Batch 1",
            "quantity": 97,
            "unit_price": 76.08
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_025.txt",
      "ground_truth": {
        "buyer": "Expert Consulting",
        "supplier": "Manufacturing Excellence",
        "po_number": "PO-3790-25",
        "date": "2024-10-07",
        "delivery_date": null,
        "currency": "JPY",
        "total": 138519.18,
        "items": [
          {
            "item_name": "Manufactured Parts - Batch 1",
            "quantity": 138,
            "unit_price": 461.86
          },
          {
            "item_name": "Assembly Materials - Batch 2",
            "quantity": 177,
            "unit_price": 422.5
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_026.txt",
      "ground_truth": {
        "buyer": "Expert Consulting",
        "supplier": "Standard Supplies Ltd",
        "po_number": "PO-6059-26",
        "date": "2024-02-23",
        "delivery_date": null,
        "currency": "JPY",
        "total": 75102.59,
        "items": [
          {
            "item_name": "Assembly Materials - Batch 1",
            "quantity": 55,
            "unit_price": 176.77
          },
          {
            "item_name": "Manufactured Parts - Batch 2",
            "quantity": 164,
            "unit_price": 398.66
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_027.txt",
      "ground_truth": {
        "buyer": "Professional Services Inc",
        "supplier": "Tech Components Ltd",
        "po_number": "PO-2333-27",
        "date": "2024-08-31",
        "delivery_date": null,
        "currency": "GBP",
        "total": 139427.49,
        "items": [
          {
            "item_name": "Raw Materials - Batch 1",
            "quantity": 168,
            "unit_price": 440.82
          },
          {
            "item_name": "Office Equipment - Batch 2",
            "quantity": 85,
            "unit_price": 493.89
          },
          {
            "item_name": "Assembly Materials - Batch 3",
            "quantity": 52,
            "unit_price": 449.79
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_028.txt",
      "ground_truth": {
        "buyer": "Digital Services Co",
        "supplier": "Manufacturing Excellence",
        "po_number": "PO-9538-28",
        "date": "2024-09-13",
        "delivery_date": null,
        "currency": "GBP",
        "total": 171714.44,
        "items": [
          {
            "item_name": "Shipping Supplies - Batch 1",
            "quantity": 147,
            "unit_price": 225.68
          },
          {
            "item_name": "Manufactured Parts - Batch 2",
            "quantity": 159,
            "unit_price": 414.25
          },
          {
            "item_name": "Shipping Supplies - Batch 3",
            "quantity": 157,
            "unit_price": 462.89
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_029.txt",
      "ground_truth": {
        "buyer": "Smart Manufacturing",
        "supplier": "Standard Supplies Ltd",
        "po_number": "PO-1704-29",
        "date": "2024-11-03",
        "delivery_date": "2024-12-03",
        "currency": "INR",
        "total": 35586.18,
        "items": [
          {
            "item_name": "Assembly Materials - Batch 1",
            "quantity": 122,
            "unit_price": 291.69
          }
        ]
      }
    },
    {
      "file": "data/raw_documents/pos/po_030.txt",
      "ground_truth": {
        "buyer": "Technology Partners",
        "supplier": "Bulk Supply Ltd",
        "po_number": "PO-5214-30",
        "date": "2024-04-26",
        "delivery_date": "2024-05-10",
        "currency": "GBP",
        "total": 47343.29,
        "items": [
          {
            "item_name": "Manufactured Parts - Batch 1",
            "quantity": 14,
            "unit_price": 415.0
          },
          {
            "item_name": "Assembly Materials - Batch 2",
            "quantity": 141,
            "unit_price": 282.93
          },
          {
            "item_name": "Raw Materials - Batch 3",
            "quantity": 68,
            "unit_price": 24.12
          }
        ]
      }
    }
    ]

jsonl_file_path = "data/curated_train.jsonl"

with open(jsonl_file_path, "w", encoding="utf-8") as f:
    for item in raw_data:
        if "input_text" in item and "output_json" in item:
            input_text = item["input_text"]
            output_json = item["output_json"]
        else:
            with open(item["file"], "r", encoding="utf-8") as source_f:
                input_text = source_f.read().strip()
            output_json = item["ground_truth"]

        # Construct the strict LlamaFactory format
        llamafactory_row = {
            "instruction": INSTRUCTION,
            "input": input_text,
            "output": json.dumps(output_json) # CRITICAL: Stringify the output JSON
        }
        # Write single line
        f.write(json.dumps(llamafactory_row) + "\n")

print(f"✅ Successfully wrote {len(raw_data)} examples to {jsonl_file_path}")
print("🚀 NEXT STEP: Boot LlamaFactory and load this file.")