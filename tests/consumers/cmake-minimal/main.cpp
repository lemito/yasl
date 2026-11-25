#include <yasl/core/span.h>
#include <yasl/io/file.h>

int main() {
  int values[] = {1, 2, 3};
  yasl::Span<int> span(values, 3);
  if (span.size() != 3) return 1;
  yasl::io::println("YASL CMAKE MINIMAL OK {}", span.size());
  return 0;
}
