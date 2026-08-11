.PHONY: eval judge router dashboard

# make eval MODEL=gpt-4o-mini SUITE=tau_bench_retail
eval:
	python -m harness.runner --model $(MODEL) --suite $(SUITE)

judge:
	python -m harness.graders.llm_judge --traces data/traces

router:
	python -m router.train

dashboard:
	streamlit run dashboard/app.py
