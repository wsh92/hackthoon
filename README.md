{
    "openapi": "3.0.1",
    "info": {
        "title": "BankWeb API",
        "version": "v1"
    },
    "paths": {
        "/api/Admin/Transactions": {
            "get": {
                "tags": [
                    "Admin"
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/TransactionRespDataTableResp"
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Admin/GetAllUsers": {
            "get": {
                "tags": [
                    "Admin"
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/AdminUserInfoRespDataTableResp"
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/AdminStore/GetAllPurchases": {
            "get": {
                "tags": [
                    "AdminStore"
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "array",
                                    "items": {
                                        "type": "array",
                                        "items": {
                                            "$ref": "#/components/schemas/PurcahseHistoryItemResp"
                                        }
                                    }
                                }
                            }
                        }
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/AdminStore/GetStoreItems": {
            "get": {
                "tags": [
                    "AdminStore"
                ],
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/StoreItemListResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/AdminStore/Create": {
            "post": {
                "tags": [
                    "AdminStore"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/StoreItemBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/AdminStore/Get/{id}": {
            "get": {
                "tags": [
                    "AdminStore"
                ],
                "parameters": [
                    {
                        "$ref": "#/components/parameters/PathId"
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/StoreItem"
                                }
                            }
                        }
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/AdminStore/Edit/{id}": {
            "post": {
                "tags": [
                    "AdminStore"
                ],
                "parameters": [
                    {
                        "$ref": "#/components/parameters/PathId"
                    }
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/StoreItemBody"
                },
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/StoreItem"
                                }
                            }
                        }
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/AdminStore/DeleteStoreItem": {
            "post": {
                "tags": [
                    "AdminStore"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/StoreItemBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Auth/Login": {
            "post": {
                "tags": [
                    "Auth"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/UserModelBody"
                },
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/UserModel"
                                }
                            }
                        }
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    }
                }
            }
        },
        "/api/Auth/Logout": {
            "get": {
                "tags": [
                    "Auth"
                ],
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    }
                }
            }
        },
        "/api/Auth/Register": {
            "post": {
                "tags": [
                    "Auth"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/UserModelBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    }
                }
            }
        },
        "/api/Auth/PasswordRecovery": {
            "post": {
                "tags": [
                    "Auth"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/UserModelBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    }
                }
            }
        },
        "/api/Auth/Recover": {
            "post": {
                "tags": [
                    "Auth"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/UserModelBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    }
                }
            }
        },
        "/api/ContactUs/ContactUs": {
            "post": {
                "tags": [
                    "ContactUs"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/UserModelBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    }
                }
            }
        },
        "/api/PortalSearch/Index": {
            "get": {
                "tags": [
                    "PortalSearch"
                ],
                "parameters": [
                    {
                        "name": "searchString",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success"
                    }
                }
            }
        },
        "/api/Search/FindUser": {
            "get": {
                "tags": [
                    "Search"
                ],
                "parameters": [
                    {
                        "name": "term",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "array",
                                    "items": {
                                        "type": "string"
                                    }
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Store/GetStoreItems": {
            "get": {
                "tags": [
                    "Store"
                ],
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/StoreItemListResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Store/GetHistory": {
            "get": {
                "tags": [
                    "Store"
                ],
                "parameters": [
                    {
                        "name": "username",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "array",
                                    "items": {
                                        "$ref": "#/components/schemas/PurcahseHistoryItemResp"
                                    }
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Store/BuyProduct": {
            "post": {
                "tags": [
                    "Store"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/BuyProductReqBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Transaction/Get/{id}": {
            "get": {
                "tags": [
                    "Transaction"
                ],
                "parameters": [
                    {
                        "$ref": "#/components/parameters/PathId"
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/TransactionDBModel"
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    },
                    "404": {
                        "$ref": "#/components/responses/NotFoundResponse"
                    }
                }
            }
        },
        "/api/Transaction/GetTransactions": {
            "get": {
                "tags": [
                    "Transaction"
                ],
                "parameters": [
                    {
                        "name": "start",
                        "in": "query",
                        "schema": {
                            "type": "integer",
                            "format": "int32"
                        }
                    },
                    {
                        "name": "length",
                        "in": "query",
                        "schema": {
                            "type": "integer",
                            "format": "int32"
                        }
                    },
                    {
                        "name": "search[value]",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/TransactionRespDataTableResp"
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Transaction/GetTransactionHistory": {
            "get": {
                "tags": [
                    "Transaction"
                ],
                "parameters": [
                    {
                        "name": "userName",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "array",
                                    "items": {
                                        "$ref": "#/components/schemas/TransactionResp"
                                    }
                                }
                            }
                        }
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/Transaction/Create": {
            "post": {
                "tags": [
                    "Transaction"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/TransactionDBModelBody"
                },
                "responses": {
                    "200": {
                        "$ref": "#/components/responses/EmptyResultResponse"
                    },
                    "400": {
                        "$ref": "#/components/responses/BadRequestResponse"
                    },
                    "401": {
                        "$ref": "#/components/responses/UnauthorizedResponse"
                    }
                }
            }
        },
        "/api/User/ProfileImage": {
            "get": {
                "tags": [
                    "User"
                ],
                "parameters": [
                    {
                        "name": "user",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success"
                    }
                }
            },
            "post": {
                "tags": [
                    "User"
                ],
                "requestBody": {
                    "$ref": "#/components/requestBodies/NewImageModelBody"
                },
                "responses": {
                    "200": {
                        "description": "Success"
                    }
                }
            }
        },
        "/api/User/GetAvailableFunds": {
            "get": {
                "tags": [
                    "User"
                ],
                "parameters": [
                    {
                        "name": "user",
                        "in": "query",
                        "schema": {
                            "type": "string",
                            "nullable": true
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "$ref": "#/components/schemas/AccountBalanceResp"
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    "components": {
        "parameters": {
            "PathId": {
                "name": "id",
                "in": "path",
                "required": true,
                "schema": {
                    "type": "integer",
                    "format": "int32"
                }
            }
        },
        "requestBodies": {
            "UserModelBody": {
                "content": {
                    "application/json": {
                        "schema": {
                            "$ref": "#/components/schemas/UserModel"
                        }
                    },
                    "text/json": {
                        "schema": {
                            "$ref": "#/components/schemas/UserModel"
                        }
                    },
                    "application/*+json": {
                        "schema": {
                            "$ref": "#/components/schemas/UserModel"
                        }
                    }
                }
            },
            "StoreItemBody": {
                "content": {
                    "application/json": {
                        "schema": {
                            "$ref": "#/components/schemas/StoreItem"
                        }
                    },
                    "text/json": {
                        "schema": {
                            "$ref": "#/components/schemas/StoreItem"
                        }
                    },
                    "application/*+json": {
                        "schema": {
                            "$ref": "#/components/schemas/StoreItem"
                        }
                    }
                }
            },
            "BuyProductReqBody": {
                "content": {
                    "application/json": {
                        "schema": {
                            "$ref": "#/components/schemas/BuyProductReq"
                        }
                    },
                    "text/json": {
                        "schema": {
                            "$ref": "#/components/schemas/BuyProductReq"
                        }
                    },
                    "application/*+json": {
                        "schema": {
                            "$ref": "#/components/schemas/BuyProductReq"
                        }
                    }
                }
            },
            "TransactionDBModelBody": {
                "content": {
                    "application/json": {
                        "schema": {
                            "$ref": "#/components/schemas/TransactionDBModel"
                        }
                    },
                    "text/json": {
                        "schema": {
                            "$ref": "#/components/schemas/TransactionDBModel"
                        }
                    },
                    "application/*+json": {
                        "schema": {
                            "$ref": "#/components/schemas/TransactionDBModel"
                        }
                    }
                }
            },
            "NewImageModelBody": {
                "content": {
                    "application/json": {
                        "schema": {
                            "$ref": "#/components/schemas/NewImageModel"
                        }
                    },
                    "text/json": {
                        "schema": {
                            "$ref": "#/components/schemas/NewImageModel"
                        }
                    },
                    "application/*+json": {
                        "schema": {
                            "$ref": "#/components/schemas/NewImageModel"
                        }
                    }
                }
            }
        },
        "responses": {
            "UnauthorizedResponse": {
                "description": "Unauthorized"
            },
            "BadRequestResponse": {
                "description": "Bad Request"
            },
            "NotFoundResponse": {
                "description": "Not Found"
            },
            "EmptyResultResponse": {
                "description": "Success",
                "content": {
                    "application/json": {
                        "schema": {
                            "$ref": "#/components/schemas/EmptyResult"
                        }
                    }
                }
            },
            "StoreItemListResponse": {
                "description": "Success",
                "content": {
                    "application/json": {
                        "schema": {
                            "type": "array",
                            "items": {
                                "$ref": "#/components/schemas/StoreItem"
                            }
                        }
                    }
                }
            }
        },
        "schemas": {
            "TransactionResp": {
                "type": "object",
                "properties": {
                    "id": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "senderId": {
                        "type": "string",
                        "nullable": true
                    },
                    "receiverId": {
                        "type": "string",
                        "nullable": true
                    },
                    "dateTime": {
                        "type": "string",
                        "nullable": true
                    },
                    "reason": {
                        "type": "string",
                        "nullable": true
                    },
                    "amount": {
                        "type": "number",
                        "format": "double"
                    },
                    "reference": {
                        "type": "string",
                        "nullable": true
                    },
                    "senderName": {
                        "type": "string",
                        "nullable": true
                    },
                    "senderSurname": {
                        "type": "string",
                        "nullable": true
                    },
                    "receiverName": {
                        "type": "string",
                        "nullable": true
                    },
                    "receiverSurname": {
                        "type": "string",
                        "nullable": true
                    }
                }
            },
            "DataTableResp": {
                "type": "object",
                "description": "Base paginated response wrapper. Used by TransactionRespDataTableResp and AdminUserInfoRespDataTableResp.",
                "properties": {
                    "recordsTotal": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "recordsFiltered": {
                        "type": "integer",
                        "format": "int32"
                    }
                }
            },
            "TransactionRespDataTableResp": {
                "allOf": [
                    {
                        "$ref": "#/components/schemas/DataTableResp"
                    },
                    {
                        "type": "object",
                        "properties": {
                            "data": {
                                "type": "array",
                                "items": {
                                    "$ref": "#/components/schemas/TransactionResp"
                                },
                                "nullable": true
                            }
                        }
                    }
                ]
            },
            "AdminUserInfoResp": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "nullable": true
                    },
                    "surname": {
                        "type": "string",
                        "nullable": true
                    },
                    "username": {
                        "type": "string",
                        "nullable": true
                    },
                    "role": {
                        "type": "integer",
                        "format": "int32"
                    }
                }
            },
            "AdminUserInfoRespDataTableResp": {
                "allOf": [
                    {
                        "$ref": "#/components/schemas/DataTableResp"
                    },
                    {
                        "type": "object",
                        "properties": {
                            "data": {
                                "type": "array",
                                "items": {
                                    "$ref": "#/components/schemas/AdminUserInfoResp"
                                },
                                "nullable": true
                            }
                        }
                    }
                ]
            },
            "PurcahseHistoryItemResp": {
                "type": "object",
                "properties": {
                    "purchaseTime": {
                        "type": "string",
                        "format": "date-time"
                    },
                    "name": {
                        "type": "string",
                        "nullable": true
                    },
                    "description": {
                        "type": "string",
                        "nullable": true
                    },
                    "quantity": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "price": {
                        "type": "number",
                        "format": "double"
                    },
                    "userName": {
                        "type": "string",
                        "nullable": true
                    }
                }
            },
            "StoreItem": {
                "type": "object",
                "properties": {
                    "id": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "name": {
                        "type": "string",
                        "nullable": true
                    },
                    "description": {
                        "type": "string",
                        "nullable": true
                    },
                    "price": {
                        "type": "number",
                        "format": "double"
                    },
                    "installments": {
                        "type": "integer",
                        "format": "int32"
                    }
                }
            },
            "EmptyResult": {
                "type": "object"
            },
            "UserModel": {
                "type": "object",
                "properties": {
                    "id": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "userName": {
                        "type": "string",
                        "nullable": true
                    },
                    "password": {
                        "type": "string",
                        "nullable": true
                    },
                    "name": {
                        "type": "string",
                        "nullable": true
                    },
                    "surname": {
                        "type": "string",
                        "nullable": true
                    },
                    "userRight": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "accountNumber": {
                        "type": "string",
                        "nullable": true
                    },
                    "cookie": {
                        "type": "string",
                        "nullable": true
                    },
                    "status": {
                        "type": "string",
                        "nullable": true
                    },
                    "siteAction": {
                        "type": "string",
                        "nullable": true
                    },
                    "token": {
                        "type": "string",
                        "nullable": true
                    }
                }
            },
            "BuyProductReq": {
                "type": "object",
                "properties": {
                    "id": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "quantity": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "price": {
                        "type": "number",
                        "format": "double"
                    }
                }
            },
            "TransactionDBModel": {
                "type": "object",
                "properties": {
                    "id": {
                        "type": "integer",
                        "format": "int32"
                    },
                    "senderId": {
                        "type": "string",
                        "nullable": true
                    },
                    "receiverId": {
                        "type": "string",
                        "nullable": true
                    },
                    "transactionDateTime": {
                        "type": "string",
                        "format": "date-time"
                    },
                    "reason": {
                        "type": "string",
                        "nullable": true
                    },
                    "amount": {
                        "type": "number",
                        "format": "double"
                    },
                    "reference": {
                        "type": "string",
                        "nullable": true
                    }
                }
            },
            "NewImageModel": {
                "type": "object",
                "properties": {
                    "username": {
                        "type": "string",
                        "nullable": true
                    },
                    "imageUrl": {
                        "type": "string",
                        "nullable": true
                    }
                }
            },
            "AccountBalanceResp": {
                "type": "object",
                "properties": {
                    "balance": {
                        "type": "number",
                        "format": "double"
                    }
                }
            }
        }
    }
}
