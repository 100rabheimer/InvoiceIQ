import re


# ==================================================
# CLEAN AMOUNT
# ==================================================

def clean_amount(value):

    if value is None:
        return None

    value = value.replace(",", "").strip()

    try:
        return float(value)

    except ValueError:
        return None


# ==================================================
# EXTRACT INVOICE DATA
# ==================================================

def extract_invoice_data(text):

    invoice_data = {

        "vendor_name": None,

        "invoice_number": None,

        "invoice_date": None,

        "customer_name": None,

        "customer_address": None,

        "customer_gstin": None,

        "items": [],

        "subtotal": None,

        "tax_rate": None,

        "tax": None,

        "total": None

    }


    # ==================================================
    # CLEAN TEXT
    # ==================================================

    lines = [

        line.strip()

        for line in text.splitlines()

        if line.strip()

    ]


    # ==================================================
    # VENDOR NAME
    # ==================================================

    if lines:

        invoice_data["vendor_name"] = lines[0]


    # ==================================================
    # INVOICE NUMBER
    # ==================================================

    invoice_number_match = re.search(

        r"\bGST-\d{4}-\d{2}\b",

        text,

        re.IGNORECASE

    )

    if invoice_number_match:

        invoice_data["invoice_number"] = (

            invoice_number_match.group()

        )


    # ==================================================
    # INVOICE DATE
    # ==================================================

    date_match = re.search(

        r"\b\d{1,2}-[A-Za-z]{3}-\d{4}\b",

        text

    )

    if date_match:

        invoice_data["invoice_date"] = (

            date_match.group()

        )


    # ==================================================
    # CUSTOMER NAME
    # ==================================================

    for index, line in enumerate(lines):

        if line.lower() == "customer detail":

            if index + 1 < len(lines):

                invoice_data["customer_name"] = (

                    lines[index + 1]

                )

            break


    # ==================================================
    # CUSTOMER ADDRESS
    # ==================================================

    address_index = None


    for index, line in enumerate(lines):

        if line.lower().startswith("address"):

            address_index = index

            break


    if address_index is not None:

        address_parts = []


        first_line = re.sub(

            r"^Address\s*",

            "",

            lines[address_index],

            flags=re.IGNORECASE

        )


        if first_line:

            address_parts.append(first_line)


        for line in lines[address_index + 1:]:

            lower_line = line.lower()


            if lower_line.startswith("phone"):

                break


            if lower_line.startswith("gstin"):

                break


            if lower_line == "tax invoice":

                break


            address_parts.append(line)


        invoice_data["customer_address"] = (

            " ".join(address_parts)

        )


    # ==================================================
    # CUSTOMER GSTIN
    # ==================================================

    gstin_pattern = (

        r"\b\d{2}[A-Z]{5}\d{4}[A-Z]\d[A-Z][A-Z0-9]\b"

    )


    customer_gstin_match = re.search(

        r"GSTIN\s+("

        + gstin_pattern

        + r")",

        text,

        re.IGNORECASE

    )


    if customer_gstin_match:

        invoice_data["customer_gstin"] = (

            customer_gstin_match.group(1)

        )


    # ==================================================
    # ITEMS
    # ==================================================

    item_pattern = re.compile(

        r"^(.+?)\s+"

        r"(\d{4})\s+"

        r"([\d,]+\.\d{2})$",

        re.IGNORECASE

    )


    for line in lines:

        item_match = item_pattern.match(line)


        if not item_match:

            continue


        product_name = (

            item_match.group(1).strip()

        )


        hsn_sac = (

            item_match.group(2)

        )


        rate = clean_amount(

            item_match.group(3)

        )


        invoice_data["items"].append({

            "name": product_name,

            "hsn_sac": hsn_sac,

            "quantity": 1,

            "unit": "NOS",

            "rate": rate,

            "taxable_value": rate

        })


    # ==================================================
    # SUBTOTAL
    # ==================================================

    if invoice_data["items"]:

        subtotal = sum(

            item["taxable_value"]

            for item in invoice_data["items"]

            if item["taxable_value"] is not None

        )


        invoice_data["subtotal"] = round(

            subtotal,

            2

        )


    # ==================================================
    # TAX RATE
    # ==================================================

    tax_rate_match = re.search(

        r"IGST\s*"

        r"\(\s*([\d.]+)\s*%\s*\)",

        text,

        re.IGNORECASE

    )


    if tax_rate_match:

        invoice_data["tax_rate"] = float(

            tax_rate_match.group(1)

        )


    # ==================================================
    # TAX AMOUNT
    # ==================================================

    amount_matches = re.findall(

        r"\b\d{1,3}(?:,\d{3})*\.\d{2}\b",

        text

    )


    amounts = [

        clean_amount(amount)

        for amount in amount_matches

    ]


    amounts = [

        amount

        for amount in amounts

        if amount is not None

    ]


    subtotal = invoice_data["subtotal"]


    if subtotal is not None:

        subtotal_index = text.find(

            f"{subtotal:,.2f}"

        )


        if subtotal_index != -1:

            text_after_subtotal = (

                text[subtotal_index:]

            )


            after_subtotal_amounts = re.findall(

                r"\b\d{1,3}(?:,\d{3})*\.\d{2}\b",

                text_after_subtotal

            )


            after_subtotal_amounts = [

                clean_amount(amount)

                for amount in after_subtotal_amounts

            ]


            after_subtotal_amounts = [

                amount

                for amount in after_subtotal_amounts

                if amount != subtotal

            ]


            if after_subtotal_amounts:

                invoice_data["tax"] = (

                    after_subtotal_amounts[0]

                )


    # ==================================================
    # TOTAL
    # ==================================================

    if (

        invoice_data["subtotal"] is not None

        and invoice_data["tax"] is not None

    ):

        invoice_data["total"] = round(

            invoice_data["subtotal"]

            + invoice_data["tax"],

            2

        )


    # ==================================================
    # RETURN FINAL DATA
    # ==================================================

    return invoice_data