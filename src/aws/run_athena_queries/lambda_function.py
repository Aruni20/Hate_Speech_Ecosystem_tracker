import boto3
import time

def lambda_handler(event, context):
    athena_client = boto3.client('athena')
    database = 'alpha_hatespeech'  # Your Glue database
    table_name = 'reddit_ingest'   # Your table name
    output_location = 's3://teamalpha2/athena/'  # S3 location for query results
    
    # Define your Athena queries
    queries = [
        f"SELECT count(*) as no_of_posts FROM \"{database}\".\"{table_name}\"",
        f"SELECT count(*) as harmful_posts FROM \"{database}\".\"{table_name}\" WHERE is_harmful = true",
        f"SELECT count(*) as hate_speech FROM \"{database}\".\"{table_name}\" WHERE label IN (1,0)",
        f"SELECT COUNT(*) AS suspected_bot FROM \"{database}\".\"{table_name}\" WHERE is_bot_or_coordinated_user = true"
    ]
    
    query_execution_ids = []
    
    try:
        # Start each query
        for query in queries:
            response = athena_client.start_query_execution(
                QueryString=query,
                QueryExecutionContext={'Database': database},
                ResultConfiguration={'OutputLocation': output_location}
            )
            query_execution_ids.append(response['QueryExecutionId'])
            print(f"Started query: {query} with execution ID: {response['QueryExecutionId']}")
        
        # Wait for all queries to complete
        for query_id in query_execution_ids:
            while True:
                response = athena_client.get_query_execution(QueryExecutionId=query_id)
                state = response['QueryExecution']['Status']['State']
                if state in ['SUCCEEDED', 'FAILED', 'CANCELLED']:
                    if state == 'SUCCEEDED':
                        print(f"Query {query_id} succeeded")
                    else:
                        raise Exception(f"Query {query_id} failed: {response['QueryExecution']['Status']['StateChangeReason']}")
                    break
                time.sleep(2)  # Wait 2 seconds before checking again
        
        return {
            'statusCode': 200,
            'body': 'All Athena queries executed successfully'
        }
    
    except Exception as e:
        print(f"Error: {str(e)}")
        raise e