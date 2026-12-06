.PHONY: test fixtures hooks selftest verify ds-verify interrogate ready retro eval grade lint-doc writing-eval writing-grade plan-eval plan-grade dialogue-eval

test:            ## unit tests (checks, parser, grader, guard, hook)
	python3 -m pytest -q

fixtures:        ## regenerate the synthetic fixtures and gold (deterministic)
	python3 eval/make_fixtures.py

hooks:           ## enable the denylist hook in this repo
	git config core.hooksPath .githooks

selftest:        ## safety-envelope self-test for the reference runner
	python3 safety/selftest.py

verify:          ## make verify READOUT=readout.md: every number traces to a logged query or check
	python3 skills/ds-mode/tools/verify_readout.py $(READOUT)

ds-verify:       ## make ds-verify READOUT=readout.md ARGS="--db warehouse.db --request request.md": replay and check a finished readout
	python3 skills/ds-verify/tools/ds_verify.py $(READOUT) $(ARGS)

interrogate:     ## make interrogate READOUT=readout.md REQUEST=request.md FAMILY=claude: a reviewer of another model family (uses model credits)
	python3 skills/ds-interrogate/tools/interrogate.py $(READOUT) --request $(REQUEST) --analyst-family $(FAMILY) $(ARGS)

ready:           ## make ready ARGS="--project DIR --db FILE": audit a work project for what ds-mode needs
	python3 skills/ds-ready/tools/audit.py $(ARGS)

retro:           ## make retro ARGS="--analyses DIR ..." or ARGS="--results eval/results/<dir>": mistakes that repeat
	python3 skills/ds-retro/tools/retro.py $(ARGS)

eval:            ## three arms x all fixtures x 3 runs (costs model usage)
	python3 eval/run_arms.py --runs 3 --model sonnet --parallel 6

grade:           ## make grade RUN=eval/results/<dir>
	python3 eval/grade.py $(RUN)

lint-doc:        ## make lint-doc DOC=path.md TYPE=readout|memo|plan|handover|reference|other
	python3 skills/doc-tighten/tools/doc_lint.py $(DOC) --type $(TYPE)

writing-eval:    ## baseline vs ds-doc on the writing tasks (uses model credits)
	python3 eval/writing/run_writing.py --runs 3 --model sonnet --parallel 6

writing-grade:   ## make writing-grade RUN=eval/writing/results/<dir>
	python3 eval/writing/grade_writing.py $(RUN)

plan-eval:       ## baseline vs ds-plan on the plan tasks, two turns each (uses model credits)
	python3 eval/plan/run_plan.py --runs 3 --model sonnet --parallel 6

plan-grade:      ## make plan-grade RUN=eval/plan/results/<dir>
	python3 eval/plan/grade_plan.py $(RUN)

dialogue-eval:   ## replay a development dialogue; requires explicit ARGS (uses model credits)
	python3 eval/dialogue/run_dialogue.py $(ARGS)
