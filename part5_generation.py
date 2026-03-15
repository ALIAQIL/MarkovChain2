"""
Part 5: Text Generation
Generate new text by sampling from the Markov model.

Classes: IIA, IDF, 2SCL (2025-2026)
"""

import random
from typing import Optional, Dict
from part2_preprocessing import VOCAB


def sample_from_distribution(prob_dist: Dict[str, float], top_k: Optional[int] = None) -> str:
    """
    Sample a character from a probability distribution.
    
    TODO: Implement sampling:
        1. If top_k is specified, keep only k most likely chars and renormalize
        2. Use random.choices() with weights to sample
    
    Args:
        prob_dist: Dictionary {char: probability}
        top_k: If set, sample only from top k most probable characters
    
    Returns:
        Sampled character
    """
    if(top_k == 0):
        raise ValueError("Top_K can not be 0! It can be only None or int superior to 0!")

    prob_dist1 = []

    for key in prob_dist:
        prob_dist1.append((key,prob_dist[key]))
    
    prob_dist1.sort(key = lambda x : -x[1])
    if(top_k!=None):
        prob_dist1 = prob_dist1[:top_k]
    
    elements = [x[0] for x in prob_dist1]
    probas = [x[1] for x in prob_dist1]
    suma = sum(probas)
    for i in range(len(probas)):
        probas[i] = probas[i]/suma
    
    choice = random.choices(elements,weights=probas)
    return choice[0]

def generate_text(model: dict, max_length: int = 200, 
                  top_k: Optional[int] = None, seed: Optional[int] = None) -> str:
    """
    Generate text using first-order Markov model.
    
    TODO: Implement generation algorithm:
        1. Start with '^'
        2. While not reached max_length and not generated '$':
           a. Get probability distribution for current character
           b. Sample next character
           c. Append to result
           d. Update current character
        3. Return generated string (including markers or clean, your choice)
    
    Args:
        model: Probability matrix
        max_length: Maximum characters to generate
        top_k: Optional restriction to top-k sampling
        seed: Random seed for reproducibility
    
    Returns:
        Generated text string
    """
    if seed is not None:
        random.seed(seed)
    
    text = "^"
    i = 0
    while(i<max_length and text[-1]!="$"):
        dis_x = model[text[-1]]
        x = sample_from_distribution(dis_x,top_k)
        i+=1
        text+= x
    return text

def compare_sampling_strategies(model: dict, num_samples: int = 3):
    """
    Compare different sampling strategies.
    
    This helps understand the creativity vs. coherence trade-off.
    """
    print("="*60)
    print("SAMPLING STRATEGY COMPARISON")
    print("="*60)
    
    strategies = [
        (None, "Full sampling (diverse, sometimes weird)"),
        (10, "Top-10 (balanced)"),
        (5, "Top-5 (more conservative)"),
        (1, "Greedy (deterministic, repetitive)"),
    ]
    
    for top_k, description in strategies:
        print(f"\n{description}:")
        print("-" * 40)
        for i in range(num_samples):
            generated = generate_text(model, max_length=100, top_k=top_k, seed=42+i)
            # Clean up for display
            clean = generated.replace('^', '').replace('$', '')
            print(f"  {i+1}. {clean}")


def main():
    print("This module requires a trained model from part3.")
    print("Run the full pipeline (main.py) to test generation.")
    
    # Demonstrate sampling with dummy uniform distribution
    dummy_dist = {c: 1/29 for c in VOCAB}
    
    print("\nDemonstrating sampling from uniform distribution:")
    samples = [sample_from_distribution(dummy_dist) for _ in range(20)]
    print("Samples:", ''.join(samples))

if __name__ == "__main__":
    main()