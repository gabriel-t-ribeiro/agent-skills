#import "template.typ": report

#show: report.with(
  title: "Report Title",
  author: "Author Name",
  date: datetime.today().display(),
)

#include "chapters/01_introduction.typ"
