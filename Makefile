.PHONY: paper review clean

paper:
	cd ms && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

clean:
	cd ms && latexmk -C main.tex

review: evidence research_notes/grant/index.html reports/mail_ballots_and_turnout.html
	cd reports && pandoc 'Large effects on vote choice.md' -o vote_choice_review.pdf \
		--pdf-engine=xelatex -V geometry:margin=0.8in -V fontsize=10pt -V papersize=letter \
		-V mainfont=texgyrepagella-regular.otf \
		-V mainfontoptions=BoldFont=texgyrepagella-bold.otf,ItalicFont=texgyrepagella-italic.otf,BoldItalicFont=texgyrepagella-bolditalic.otf \
		-V colorlinks=true -V urlcolor=blue

.PHONY: evidence
evidence:
	python3 scripts/render_evidence.py

research_notes/grant/index.html: research_notes/grant/README.md
	pandoc --standalone --metadata pagetitle="Grant’s Texas ballot-order estimates" "$<" -o "$@"

reports/mail_ballots_and_turnout.html: reports/Mail\ ballots\ and\ turnout.md
	pandoc --standalone -V maxwidth=58em --metadata pagetitle="Mail ballots and turnout" "$<" -o "$@"
