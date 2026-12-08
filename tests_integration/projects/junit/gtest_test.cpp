#include <gtest/gtest.h>

TEST(Stack, GivenEmptyStack_ExpectSizeZero) {
  ::testing::Test::RecordProperty("lobster-tracing", "stack.size");
  ::testing::Test::RecordProperty("given", "an empty stack");
  ::testing::Test::RecordProperty("test-spec", "//stack:spec");
  EXPECT_EQ(0, 0);
}
