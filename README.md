# AWS Serverless Text-to-Speech Converter

## Project Overview

The AWS Serverless Text-to-Speech Converter is a cloud-based application developed using Amazon Web Services (AWS), Python, and Boto3.

The application automatically converts uploaded text files into MP3 audio files using Amazon Polly.

Whenever a `.txt` file is uploaded to the source Amazon S3 bucket, an AWS Lambda function is automatically triggered. The Lambda function retrieves the text file, sends its content to Amazon Polly for speech synthesis, and stores the generated MP3 audio file in a separate destination S3 bucket.

This project demonstrates event-driven architecture, serverless computing, and integration between multiple AWS services.

## Architecture

### AWS Services Used

- **Amazon S3:** Stores uploaded text files and generated MP3 audio files.
- **AWS Lambda:** Executes the serverless text-to-speech conversion process.
- **Amazon Polly:** Converts text into natural-sounding speech.
- **AWS IAM:** Manages permissions and secure access between AWS services.

## Architecture Diagram

```text
             User
               |
               |
               v
       Source S3 Bucket
          (Text File)
               |
               |
        S3 Event Trigger
               |
               v
         AWS Lambda
          (Python)
               |
               |
        Reads Text File
               |
               v
         Amazon Polly
       (Speech Synthesis)
               |
               |
          MP3 Audio
               |
               v
      Destination S3 Bucket
          (Audio File)
```

## Project Workflow

1. The user uploads a `.txt` file to the source S3 bucket.
2. Amazon S3 generates an event notification.
3. The event automatically triggers the AWS Lambda function.
4. Lambda retrieves the uploaded text file from the source bucket.
5. The text content is extracted and processed using Python.
6. The text is sent to Amazon Polly using the Boto3 SDK.
7. Amazon Polly converts the text into MP3 audio.
8. Lambda uploads the generated audio file to the destination S3 bucket.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Lambda function implementation |
| Boto3 | AWS SDK for Python |
| Amazon S3 | Input and output file storage |
| AWS Lambda | Serverless execution |
| Amazon Polly | Text-to-Speech conversion |
| AWS IAM | Permissions and access management |

## Project Implementation

The Lambda function is developed using Python and the Boto3 library.

### Key Operations

**1. Read Text File from S3**

Uses `s3.get_object()` to retrieve the uploaded text file.

**2. Extract Text Content**

Reads and decodes the file content using UTF-8 encoding.

**3. Convert Text into Speech**

Uses `polly.synthesize_speech()` to generate speech in MP3 format.

**4. Upload Generated Audio**

Uses `s3.put_object()` to store the generated MP3 file in the destination S3 bucket.

## AWS Configuration

### 1. Create S3 Buckets

Create two separate S3 buckets:

- Source bucket: `amzn-polly-text-files`
- Destination bucket: `amzn-polly-audio-files`

### 2. Create AWS Lambda Function

- Runtime: Python
- Configure the Lambda execution role.
- Add the Python Lambda function code.
- Configure the required timeout and permissions.

### 3. Configure IAM Permissions

The Lambda execution role requires permissions for:

- `s3:GetObject` – Read text files from the source bucket.
- `s3:PutObject` – Upload MP3 files to the destination bucket.
- `polly:SynthesizeSpeech` – Generate speech using Amazon Polly.

### 4. Configure S3 Event Notification

Configure the source S3 bucket to trigger the Lambda function whenever a `.txt` file is uploaded.

### 5. Test the Application

- Upload a sample `.txt` file to the source bucket.
- Verify that Lambda executes successfully.
- Check the destination bucket for the generated `.mp3` file.
- Download and play the generated audio.

## Sample Input and Output

**Input File:** `sample.txt`

Example text:

Hello! Welcome to my AWS Serverless Text-to-Speech Converter project.

**Generated Output:** `sample.mp3`

The application automatically converts the uploaded text into speech and saves the resulting MP3 file in the destination S3 bucket.

## Key Learning Outcomes

- Understanding AWS serverless architecture.
- Implementing event-driven applications using Amazon S3.
- Developing AWS Lambda functions using Python.
- Integrating Amazon Polly for speech synthesis.
- Working with the Boto3 SDK.
- Configuring IAM roles and permissions.
- Understanding cloud storage and automated file processing.

## Future Enhancements

- Support for additional text file formats.
- Support for multiple Amazon Polly voices.
- Improved handling of large text files.
- Additional language support.

## Author

**Sowmiya Saravanan**


⭐ If you find this project interesting, feel free to explore the repository!
