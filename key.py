import boto3
import os

def list_objects_in_bucket(bucket_name, prefix):
    # 환경변수에서 AWS 자격증명을 읽어옵니다.
    s3 = boto3.client(
        's3',
        aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY')
    )

    try:
        # 지정된 버킷에서 해당 접두사(prefix)를 가진 객체들의 목록을 가져옵니다.
        response = s3.list_objects(Bucket=bucket_name, Prefix=prefix)

        # 가져온 객체 목록을 출력합니다.
        for file in response.get('Contents', []):
            print(file['Key'])

    except Exception as e:
        print(f"An error occurred: {e}")

# 실행 예시
if __name__ == "__main__":
    bucket_name = os.environ.get('S3_BUCKET', 'completesite')
    prefix = 'uploaded'
    list_objects_in_bucket(bucket_name, prefix)
