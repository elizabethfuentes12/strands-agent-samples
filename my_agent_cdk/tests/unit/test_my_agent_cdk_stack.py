import json

import aws_cdk as core
import aws_cdk.assertions as assertions

from my_agent_cdk.my_agent_cdk_stack import MyAgentCdkStack


def _template():
    app = core.App()
    return assertions.Template.from_stack(MyAgentCdkStack(app, "my-agent-cdk"))


def test_lambdas_arm64_python313_300s():
    template = _template()
    functions = template.find_resources("AWS::Lambda::Function", {
        "Properties": {"Architectures": ["arm64"], "Runtime": "python3.13", "Timeout": 300}
    })
    assert {"AgentSFunction", "StrandsAgentMultimodalLambda"} <= {
        f["Properties"]["FunctionName"] for f in functions.values()
    }


def test_bedrock_permissions_are_scoped():
    policies = _template().find_resources("AWS::IAM::Policy")
    bedrock = [
        st for p in policies.values() for st in p["Properties"]["PolicyDocument"]["Statement"]
        if "bedrock" in json.dumps(st["Action"])
    ]
    assert bedrock
    for st in bedrock:
        assert "bedrock:InvokeAgent" not in st["Action"]
        assert "*" not in st["Resource"]
        assert "inference-profile/" in json.dumps(st["Resource"])


def test_bucket_is_private_and_tls_only():
    template = _template()
    template.has_resource_properties("AWS::S3::Bucket", {
        "PublicAccessBlockConfiguration": {
            "BlockPublicAcls": True, "BlockPublicPolicy": True,
            "IgnorePublicAcls": True, "RestrictPublicBuckets": True,
        }
    })
    template.has_resource_properties("AWS::S3::BucketPolicy", {
        "PolicyDocument": {"Statement": assertions.Match.array_with([
            assertions.Match.object_like({
                "Effect": "Deny",
                "Condition": {"Bool": {"aws:SecureTransport": "false"}},
            })
        ])}
    })
