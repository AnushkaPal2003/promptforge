def compare_results(results):

    return [
        {
            "id": i + 1,
            "prompt": r["prompt"],
            "output": r["output"]
        }
        for i, r in enumerate(results)
    ]