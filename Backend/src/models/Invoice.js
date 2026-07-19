const mongoose = require("mongoose");


// ------------------------------------
// ITEM SCHEMA
// ------------------------------------

const itemSchema = new mongoose.Schema({

    description: {
        type: String,
        trim: true
    },

    quantity: {
        type: Number
    },

    unitPrice: {
        type: Number
    },

    amount: {
        type: Number
    }

});


// ------------------------------------
// INVOICE SCHEMA
// ------------------------------------

const invoiceSchema = new mongoose.Schema({

    filename: {
        type: String,
        required: true
    },

    invoiceNumber: {
        type: String,
        trim: true
    },

    invoiceDate: {
        type: String
    },

    vendor: {

        name: String,

        address: String,

        gstin: String,

        phone: String,

        email: String

    },

    customer: {

        name: String,

        address: String,

        gstin: String

    },

    items: [itemSchema],

    subtotal: {
        type: Number
    },

    tax: {
        type: Number
    },

    totalAmount: {
        type: Number
    },

    extractedText: {
        type: String
    }

}, {

    timestamps: true

});


// ------------------------------------
// EXPORT MODEL
// ------------------------------------

module.exports = mongoose.model(
    "Invoice",
    invoiceSchema
);