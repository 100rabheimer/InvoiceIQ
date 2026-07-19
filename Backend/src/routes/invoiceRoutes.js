const express = require("express");
const multer = require("multer");
const fs = require("fs");
const axios = require("axios");
const FormData = require("form-data");

const Invoice = require("../models/Invoice");

const router = express.Router();


// ==================================================
// MULTER CONFIGURATION
// ==================================================

const upload = multer({

    dest: "uploads/"

});


// ==================================================
// POST /api/invoices/process
// ==================================================

router.post(

    "/process",

    upload.array("invoices", 10),

    async (req, res) => {

        try {

            // ------------------------------------------
            // CHECK FILES
            // ------------------------------------------

            if (

                !req.files ||

                req.files.length === 0

            ) {

                return res.status(400).json({

                    message: "No invoice files uploaded"

                });

            }


            // ------------------------------------------
            // STORE PROCESSED INVOICES
            // ------------------------------------------

            const invoices = [];


            // ------------------------------------------
            // PROCESS EACH FILE
            // ------------------------------------------

            for (

                const file

                of req.files

            ) {

                console.log("\n====================================");

                console.log(

                    "PROCESSING INVOICE:",

                    file.originalname

                );


                // --------------------------------------
                // CREATE FORMDATA
                // --------------------------------------

                const formData = new FormData();


                formData.append(

                    "file",

                    fs.createReadStream(

                        file.path

                    ),

                    file.originalname

                );


                // --------------------------------------
                // SEND TO PYTHON AI SERVICE
                // --------------------------------------

                const response = await axios.post(

                    "http://127.0.0.1:8000/process-invoice",

                    formData,

                    {

                        headers:

                            formData.getHeaders()

                    }

                );


                // --------------------------------------
                // PYTHON RESPONSE
                // --------------------------------------

                const pythonResponse =

                    response.data;


                console.log(

                    "PYTHON RESPONSE RECEIVED"

                );


                // --------------------------------------
                // GET INVOICE DATA
                // --------------------------------------

                const invoice =

                    pythonResponse.invoice;


                const invoiceData =

                    invoice.structured_data;


                console.log(

                    "STRUCTURED DATA RECEIVED:"

                );


                console.log(

                    invoiceData

                );


                // --------------------------------------
                // SAVE TO MONGODB
                // --------------------------------------

                const savedInvoice =

                    await Invoice.create({

                        filename:

                            invoice.filename

                            || file.originalname,


                        invoiceNumber:

                            invoiceData.invoice_number,


                        invoiceDate:

                            invoiceData.invoice_date,


                        vendor: {

                            name:

                                invoiceData.vendor_name

                        },


                        customer: {

                            name:

                                invoiceData.customer_name,


                            address:

                                invoiceData.customer_address,


                            gstin:

                                invoiceData.customer_gstin

                        },


                        items:

                            (

                                invoiceData.items

                                || []

                            ).map(

                                (item) => ({

                                    description:

                                        item.name,


                                    quantity:

                                        item.quantity,


                                    unitPrice:

                                        item.rate,


                                    amount:

                                        item.taxable_value

                                })

                            ),


                        subtotal:

                            invoiceData.subtotal,


                        tax:

                            invoiceData.tax,


                        totalAmount:

                            invoiceData.total,


                        extractedText:

                            invoice.extracted_text

                            || ""

                    });


                console.log(

                    "INVOICE SAVED TO MONGODB"

                );


                // --------------------------------------
                // STORE RESULT
                // --------------------------------------

                invoices.push(

                    savedInvoice

                );

            }


            // ------------------------------------------
            // FINAL RESPONSE
            // ------------------------------------------

            return res.status(200).json({

                message:

                    "Invoices processed and saved successfully",


                invoices:

                    invoices

            });

        }


        catch (error) {


            console.error(

                "\nINVOICE PROCESSING ERROR:"

            );


            console.error(

                error.response?.data

                || error.message

            );


            return res.status(500).json({

                message:

                    "Invoice processing failed",


                error:

                    error.response?.data

                    || error.message

            });

        }


        finally {


            // ------------------------------------------
            // DELETE TEMPORARY FILES
            // ------------------------------------------

            if (

                req.files

            ) {


                for (

                    const file

                    of req.files

                ) {


                    if (

                        fs.existsSync(

                            file.path

                        )

                    ) {


                        fs.unlinkSync(

                            file.path

                        );


                        console.log(

                            "Temporary file deleted:",

                            file.originalname

                        );

                    }

                }

            }

        }

    }

);


module.exports = router;