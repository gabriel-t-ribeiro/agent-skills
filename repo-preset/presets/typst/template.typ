#let report(
  title: "Report Title",
  author: "Author Name",
  date: none,
  body,
) = {
  set document(title: title, author: author)
  set page(paper: "a4", margin: (x: 2.5cm, y: 2.5cm), numbering: "1")
  set text(font: ("Arimo", "Arial"), size: 10pt, hyphenate: true, top-edge: 0.716em)
  set par(justify: true, leading: 0.65em)
  set list(marker: ([•], [–], [◦]))
  set heading(numbering: "1.1")

  show heading.where(level: 1): it => {
    counter(math.equation).update(0)
    it
  }

  set math.equation(numbering: n => {
    let h = counter(heading).get()
    "(" + str(h.at(0, default: 0)) + "." + str(n) + ")"
  })

  show figure.where(kind: table): set figure.caption(position: top)
  show table: set par(justify: false)

  align(center)[
    #text(size: 18pt, weight: "bold")[#title]
    #v(0.5em)
    #text(size: 11pt)[#author]
    #if date != none [
      #v(0.2em)
      #text(size: 10pt, fill: luma(100))[#date]
    ]
    #v(1.5em)
  ]

  body
}
