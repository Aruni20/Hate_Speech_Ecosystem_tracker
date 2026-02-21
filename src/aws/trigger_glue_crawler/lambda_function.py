import boto3
import time

def lambda_handler(event, context):
    glue_client = boto3.client('glue')
    crawler_name = 'AlphaSchemaCrawler2'  # Replace with your actual crawler name
    
    try:
        # Start the Glue Crawler
        glue_client.start_crawler(Name=crawler_name)
        print(f"Started crawler: {crawler_name}")
        
        # Wait for crawler to complete
        while True:
            response = glue_client.get_crawler(Name=crawler_name)
            state = response['Crawler']['State']
            if state in ['READY', 'FAILED', 'STOPPING']:
                if state == 'READY':
                    print(f"Crawler {crawler_name} completed successfully")
                    return {
                        'statusCode': 200,
                        'body': f"Crawler {crawler_name} completed"
                    }
                else:
                    raise Exception(f"Crawler {crawler_name} failed or stopped")
            time.sleep(10)  # Wait 10 seconds before checking again
            
    except Exception as e:
        print(f"Error: {str(e)}")
        raise e