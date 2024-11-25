# LLM-Checker

The following instructions assume that `python3` is available on your machine.

To re-run our entire evaluation please first create an `api_key` file and 
include your OpenAI API key (required to interact with the LLMs via the API). Then:

```
python3 -m venv venv
source venv/bin/activate
pip3 install openai==0.28.1 sortedcontainers Levenshtein
export PYTHONPATH=$(pwd)
python3 src/main.py
```

The benchmarks problems, the buggy programs, their variants, the test cases, and all our
LLMs cached results are saved in the folder [problems](/problems). All the statistics used to fill
in the tables from the paper are available as .csv files.

