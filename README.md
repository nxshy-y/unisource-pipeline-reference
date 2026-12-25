# unisource-pipeline-reference

Automated python ETL pipeline to validate pdf files and return status  reports.

## Features:

    * custome made data cleaner and parser that stores and organize records of course informations
    * status reports are created on uploaded syllabi
    * creative reflection of an upload endpoint using Google Drive resources

## Database Set-Up

1. Install Postgres version 18
2. Host your own server

## Google Drive Set Up

1. Google Service Account

Follow this documentation below to create your service_account:
[]

Once, your service account has been created, direct the following code to the json key you have downloaded it. 

2. Oauth Account

Follow this documentation for the quickstart of your Oauth credentials:
[]

Run the quickstart once, as the token.json is created once your identify has been verified. Authentication is not needed after the first time.

3. Enable Google Drive API access

Enabling access to the google Drive api can be done through this documentation: 
[]

The quickstart provided below, creates a service to interact with the google drive. Specify the scope at which your account can interact with your drive from the Scopes List.(will provide link here) Then intialize your  google drive folder id.

## The Structure of The Folder

You would want to follow this structure below:


