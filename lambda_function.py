import boto3
import json
import logging
from urllib.parse import unquote_plus

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize AWS clients
s3 = boto3.client('s3')
polly = boto3.client('polly')

# S3 bucket names
SOURCE_BUCKET = 'amzn-polly-text-files'
DESTINATION_BUCKET = 'amzn-polly-audio-files'


def lambda_handler(event, context):

    try:
        # Process each uploaded S3 object
        for record in event['Records']:

            # Get uploaded file key
            text_file_key = unquote_plus(
                record['s3']['object']['key']
            )

            logger.info(f"Received file: {text_file_key}")

            # Check whether uploaded file is a text file
            if not text_file_key.lower().endswith('.txt'):
                logger.info("Not a text file. Skipping.")
                continue

            # Generate MP3 filename
            audio_key = text_file_key[:-4] + '.mp3'

            # STEP 1: Read text file from source S3 bucket
            logger.info("Reading text file from S3")

            response = s3.get_object(
                Bucket=SOURCE_BUCKET,
                Key=text_file_key
            )

            text = response['Body'].read().decode('utf-8').strip()

            if not text:
                raise ValueError("Uploaded text file is empty")

            # STEP 2: Convert text into speech using Amazon Polly
            logger.info("Sending text to Amazon Polly")

            polly_response = polly.synthesize_speech(
                Text=text,
                TextType='text',
                OutputFormat='mp3',
                VoiceId='Joanna'
            )

            # STEP 3: Read generated audio
            audio_stream = polly_response['AudioStream'].read()

            # STEP 4: Upload MP3 to destination S3 bucket
            logger.info("Uploading audio file to destination bucket")

            s3.put_object(
                Bucket=DESTINATION_BUCKET,
                Key=audio_key,
                Body=audio_stream,
                ContentType='audio/mpeg'
            )

            logger.info(
                f"SUCCESS: Audio uploaded successfully: {audio_key}"
            )

        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Text-to-Speech conversion completed successfully!'
            })
        }

    except Exception as e:

        logger.exception("Text-to-Speech conversion failed")

        return {
            'statusCode': 500,
            'body': json.dumps({
                'message': 'Conversion failed',
                'error': str(e)
            })
        }