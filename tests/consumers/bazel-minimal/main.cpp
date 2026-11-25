#include <yasl/core/span.h>

int main() {
  int value = 0;
  yasl::Span<int> span(&value, 1);
  return span.size() == 1 ? 0 : 1;
}
