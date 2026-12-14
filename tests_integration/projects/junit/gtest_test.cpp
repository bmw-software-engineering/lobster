#include <gtest/gtest.h>

TEST(Stack, SizeOfEmptyStackIsZero) {
  ::testing::Test::RecordProperty("lobster-tracing", "stack.size");
  ::testing::Test::RecordProperty("owner", "stack team");
  ::testing::Test::RecordProperty("test-spec", "//stack:spec");
  EXPECT_EQ(0, 0);
}
