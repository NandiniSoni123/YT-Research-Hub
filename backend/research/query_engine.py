import itertools


def generate_combinations(query):
    """
    Generate unique word combinations from the user's query.
    """

    words = query.strip().split()

    if not words:
        return []

    combinations = set()

    combinations.add(" ".join(words))

    for length in range(2, len(words) + 1):
        for combination in itertools.permutations(words, length):
            combinations.add(" ".join(combination))

    return sorted(combinations)


def add_modifiers(queries):
    """
    Add useful YouTube research modifiers to generated queries.
    """

    modifiers = [
        "live",
        "highlights",
        "match",
        "news",
        "latest",
        "today",
        "analysis",
        "prediction",
        "shorts",
    ]

    expanded_queries = set(queries)

    for query in queries:
        for modifier in modifiers:
            expanded_queries.add(f"{query} {modifier}")

    return sorted(expanded_queries)

def generate_pattern_queries(query):
    """
    Generate generic search-intent patterns for any topic.
    No topic-specific words are hard-coded.
    """

    query = query.strip()

    if not query:
        return []

    patterns = [
        query,
        f"{query} tutorial",
        f"{query} guide",
        f"{query} tips",
        f"{query} ideas",
        f"{query} examples",
        f"{query} latest",
        f"{query} news",
        f"{query} review",
        f"{query} comparison",
        f"how to {query}",
        f"best {query}",
        f"{query} vs",
    ]

    
    return list(dict.fromkeys(patterns))

def generate_research_queries(query):
    """
    Generate a complete set of research queries.

    Pipeline:
    1. Basic word combinations
    2. Search modifiers
    3. Generic search patterns
    4. Remove duplicates
    """

    query = query.strip()

    if not query:
        return []

    # Step 1: Generate word combinations
    combinations = generate_combinations(query)

    # Step 2: Add modifiers
    modified_queries = add_modifiers(combinations)

    # Step 3: Add generic search patterns
    pattern_queries = generate_pattern_queries(query)

    # Combine everything
    all_queries = (
        combinations
        + modified_queries
        + pattern_queries
    )

    # Remove duplicates
    unique_queries = list(dict.fromkeys(all_queries))

    return unique_queries