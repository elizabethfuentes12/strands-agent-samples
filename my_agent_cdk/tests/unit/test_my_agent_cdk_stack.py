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


def _arn(resource):
    parts = resource["Fn::Join"][1]
    return "".join(x if isinstance(x, str) else "${%s}" % x["Ref"] for x in parts)


def _bedrock_arns(policies, role_prefix):
    return [
        sorted(_arn(r) for r in st["Resource"])
        for name, p in policies.items() if name.startswith(role_prefix)
        for st in p["Properties"]["PolicyDocument"]["Statement"]
        if "bedrock" in json.dumps(st["Action"])
    ]


def _expected(profile_id):
    model = profile_id.split(".", 1)[1]
    return sorted([
        f"arn:${{AWS::Partition}}:bedrock:${{AWS::Region}}:${{AWS::AccountId}}:inference-profile/{profile_id}",
        f"arn:${{AWS::Partition}}:bedrock:*::foundation-model/{model}",
        f"arn:${{AWS::Partition}}:bedrock:::foundation-model/{model}",
    ])


def test_bedrock_permissions_are_scoped():
    policies = _template().find_resources("AWS::IAM::Policy")
    for p in policies.values():
        for st in p["Properties"]["PolicyDocument"]["Statement"]:
            assert "bedrock:InvokeAgent" not in st["Action"]
    haiku = _expected("global.anthropic.claude-haiku-5-5")
    nova = _expected("us.amazon.nova-2-lite-v1:0")
    assert _bedrock_arns(policies, "LambdasAgentSLambda") == [haiku]
    assert sorted(_bedrock_arns(policies, "LambdasStrandsAgentMultimodalLambda")) == sorted([haiku, nova])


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
