import os
from aws_cdk import (
    Duration,
    Stack,
    aws_lambda as _lambda,
    aws_iam as iam,
    aws_s3_notifications,
    aws_s3 as s3,
)
from constructs import Construct

from lambdas.code.project_lambdas import Lambdas
from s3_cloudfront import S3Deploy
BucketKeyName = "my-1-strands-agents-"
# Claude Haiku 5.5 via the global cross-region inference profile (ACTIVE on Amazon Bedrock).
# Lifecycle: https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html
_model_id = "global.anthropic.claude-haiku-5-5"
# Amazon Nova 2 Lite (US cross-region inference profile), used by video_reader.
_video_model_id = "us.amazon.nova-2-lite-v1:0"
BucketSampleContent = "image"


class MyAgentCdkStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        stk = Stack.of(self)
        _account = stk.account
        _partition = stk.partition
        _region = stk.region
        _stack_name = stk.stack_name

        s3_deploy = S3Deploy(self, "-image", BucketSampleContent,BucketKeyName)

        Fn  = Lambdas(self,'Lambdas')

        def bedrock_invoke(profile_id):
            # A cross-region profile needs the profile ARN plus the model ARN in every destination Region
            # (global profiles use an empty Region): https://docs.aws.amazon.com/bedrock/latest/userguide/global-cross-region-inference.html
            model = profile_id.split(".", 1)[1]
            return iam.PolicyStatement(
                actions=["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
                resources=[
                    f"arn:{_partition}:bedrock:{_region}:{_account}:inference-profile/{profile_id}",
                    f"arn:{_partition}:bedrock:*::foundation-model/{model}",
                    f"arn:{_partition}:bedrock:::foundation-model/{model}",
                ])

        Fn.weather_function.add_to_role_policy(bedrock_invoke(_model_id))
        Fn.multimodal_function.add_to_role_policy(bedrock_invoke(_model_id))
        Fn.multimodal_function.add_to_role_policy(bedrock_invoke(_video_model_id))

        s3_deploy.bucket.grant_read(Fn.multimodal_function)

        #s3_deploy.bucket.add_event_notification(s3.EventType.OBJECT_CREATED,
        #                                      aws_s3_notifications.LambdaDestination(Fn.multimodal_function),
        #                                      s3.NotificationKeyFilter(prefix=BucketSampleContent+"/"))
        
        
        Fn.multimodal_function.add_environment("REGION_NAME", _region)

        Fn.multimodal_function.add_environment("MODEL_ID", _model_id)
        Fn.weather_function.add_environment("MODEL_ID", _model_id)
        


        

        
