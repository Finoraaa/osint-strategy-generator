"""
engine.py
The strategic brain. Takes raw input, applies rules, and generates a
structured analysis object.
"""

from typing import Dict, List, Any
import knowledge
import i18n

class AnalysisResult:
    def __init__(self):
        self.approach: str = i18n.t('default_approach')
        self.high_priority: List[str] = []
        self.low_priority: List[str] = []
        self.risks: List[str] = []

class DecisionEngine:
    def __init__(self):
        pass

    def analyze(self, category_id: str, context_answers: Dict[str, Any]) -> AnalysisResult:
        """
        Ingests the category and the answers to context questions.
        Returns a populated AnalysisResult object.
        """
        result = AnalysisResult()
        
        # 1. Fetch relevant rules for this category
        rules = knowledge.get_rules(category_id)
        
        # 2. Iterate through rules
        for rule in rules:
            # Check if the rule condition is met based on context answers
            if rule.condition(context_answers):
                impact = rule.impact
                
                # Apply impacts
                if 'approach' in impact:
                    result.approach = impact['approach']
                
                if 'high_priority' in impact:
                    result.high_priority.extend(impact['high_priority'])
                    
                if 'low_priority' in impact:
                    result.low_priority.extend(impact['low_priority'])
                    
                if 'risks' in impact:
                    result.risks.extend(impact['risks'])

        # 3. Deduplication and Cleanup
        result.high_priority = list(set(result.high_priority))
        result.low_priority = list(set(result.low_priority))
        result.risks = list(set(result.risks))

        # 4. Fallbacks if lists are empty (Sanity checks)
        if not result.high_priority:
            result.high_priority.append(i18n.t('default_high_priority'))
        
        return result
