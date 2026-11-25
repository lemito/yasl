#include <yasl/cont/seq/vector.h>
#include <yasl/io/file.h>
#include <yasl/str/str.h>
#include <yasl/time/time.h>

int main() {
  yasl::Vector<int> values{3, 1, 2};
  values.sort();
  yasl::String text = "santa";
  if (values[0] != 1 || text != "santa") return 1;
  yasl::io::println("YASL CMAKE REALISTIC OK {}", yasl::Duration::secs(1));
  return 0;
}
