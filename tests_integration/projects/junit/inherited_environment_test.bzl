"""Analysis test: test_report rejects tests which inherit environment variables."""

load("@bazel_skylib//lib:unittest.bzl", "analysistest", "asserts")

def _inherited_environment_rejected_impl(ctx):
    env = analysistest.begin(ctx)
    asserts.expect_failure(
        env,
        "test_report does not support inherited test environment variables",
    )
    return analysistest.end(env)

inherited_environment_rejected_test = analysistest.make(
    _inherited_environment_rejected_impl,
    expect_failure = True,
)
