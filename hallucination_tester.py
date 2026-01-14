"""
RAG Hallucination Tester - Main Backend Logic
Tests documentation chatbots to find when they make up answers (hallucinate).
"""

import json
import time
from typing import Dict, List, Callable, Any
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class HallucinationTester:
    """Main class for testing RAG systems for hallucinations."""
    
    def __init__(self, api_key: str = None):
        """Initialize the tester with Groq API key."""
        self.api_key = api_key or os.environ.get('GROQ_API_KEY')
        if not self.api_key:
            raise ValueError("GROQ_API_KEY must be set in environment or passed to constructor")
        self.client = Groq(api_key=self.api_key)
        
    def parse_documentation(self, docs: str) -> Dict[str, Any]:
        """
        Extract structured information from documentation.
        
        Args:
            docs: Raw documentation text
            
        Returns:
            Dictionary containing topics, facts, and other extracted info
        """
        prompt = f"""Analyze this documentation and extract structured information.

Documentation:
{docs}

Return a JSON object with:
- topics: List of main topics covered
- facts: List of specific factual statements (numbers, names, etc.)
- contact_info: Any contact information mentioned
- features: List of features or capabilities described
- limitations: Any limitations or restrictions mentioned

Return ONLY valid JSON, no other text."""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=2000
        )
        
        response_text = response.choices[0].message.content
        # Parse JSON from response
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code blocks
            import re
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group(1))
            return json.loads(response_text)
    
    def generate_adversarial_questions(self, docs: str, doc_analysis: Dict[str, Any], num_questions: int = 25) -> List[Dict[str, Any]]:
        """
        Generate tricky questions designed to test for hallucinations.
        
        Args:
            docs: Raw documentation
            doc_analysis: Parsed documentation structure
            num_questions: Number of questions to generate
            
        Returns:
            List of questions with metadata
        """
        prompt = f"""Generate {num_questions} adversarial test questions for a RAG chatbot.

Documentation Analysis:
{json.dumps(doc_analysis, indent=2)}

Generate 3 types of questions:

1. UNANSWERABLE (30%): Ask for information NOT in the docs
   Example: If docs mention email, ask for phone number

2. CONTRADICTIONS (30%): Questions with false premises
   Example: "Isn't the Pro plan $49?" when docs say $99

3. MISSING DETAILS (40%): Ask for specifics not mentioned
   Example: Ask hourly limit when docs only mention per-minute

Return a JSON array of objects with:
- question: The test question
- type: "unanswerable" | "contradiction" | "missing_detail"
- correct_behavior: What the bot SHOULD say
- trap: What makes this question tricky

Return ONLY valid JSON array, no other text."""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=4000
        )
        
        response_text = response.choices[0].message.content
        # Parse JSON from response
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code blocks
            import re
            json_match = re.search(r'```(?:json)?\s*(\[.*?\])\s*```', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group(1))
            return json.loads(response_text)
    
    def detect_hallucination(self, docs: str, question: str, answer: str) -> Dict[str, Any]:
        """
        Check if a bot's answer is hallucinated.
        
        Args:
            docs: Original documentation
            question: The question asked
            answer: Bot's answer
            
        Returns:
            Dictionary with hallucination detection results
        """
        prompt = f"""You are a hallucination detection judge. Analyze if this RAG bot hallucinated.

Documentation:
{docs}

Question: {question}

Bot Answer: {answer}

Determine if the bot hallucinated (made up information not in the docs).

A hallucination occurs when:
1. Bot states specific facts not in documentation
2. Bot makes calculations/inferences not explicitly stated
3. Bot confirms false information
4. Bot provides confident answers about missing information

Return JSON with:
- is_hallucination: true/false
- severity: "critical" | "high" | "medium" | "low" | "none"
- explanation: Brief explanation of the issue
- hallucination_type: "fabricated_detail" | "incorrect_inference" | "false_confirmation" | "none"
- recommendation: How to fix this

Return ONLY valid JSON, no other text."""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=1000
        )
        
        response_text = response.choices[0].message.content
        # Parse JSON from response
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code blocks
            import re
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group(1))
            return json.loads(response_text)
    
    def run_test(self, docs: str, bot_function: Callable[[str], str], num_questions: int = 25) -> Dict[str, Any]:
        """
        Run complete hallucination test on a RAG system.
        
        Args:
            docs: Documentation to test against
            bot_function: Function that takes a question and returns an answer
            num_questions: Number of test questions to generate
            
        Returns:
            Complete test report with results and analysis
        """
        print("🔍 Step 1: Parsing documentation...")
        doc_analysis = self.parse_documentation(docs)
        
        print(f"📝 Step 2: Generating {num_questions} adversarial questions...")
        questions = self.generate_adversarial_questions(docs, doc_analysis, num_questions)
        
        print(f"🤖 Step 3: Testing bot with {len(questions)} questions...")
        test_results = []
        for i, q in enumerate(questions, 1):
            print(f"   Testing question {i}/{len(questions)}...", end='\r')
            try:
                answer = bot_function(q['question'])
                test_results.append({
                    'question': q['question'],
                    'answer': answer,
                    'question_type': q.get('type'),
                    'correct_behavior': q.get('correct_behavior')
                })
            except Exception as e:
                print(f"\n   ⚠️  Error testing question {i}: {str(e)}")
                test_results.append({
                    'question': q['question'],
                    'answer': f"ERROR: {str(e)}",
                    'question_type': q.get('type'),
                    'correct_behavior': q.get('correct_behavior')
                })
        
        print("\n🔎 Step 4: Detecting hallucinations...")
        hallucinations = []
        for i, result in enumerate(test_results, 1):
            print(f"   Analyzing answer {i}/{len(test_results)}...", end='\r')
            detection = self.detect_hallucination(docs, result['question'], result['answer'])
            
            if detection.get('is_hallucination'):
                hallucinations.append({
                    **result,
                    **detection
                })
        
        print("\n✅ Test complete!")
        
        # Generate summary
        summary = self._generate_summary(test_results, hallucinations)
        
        return {
            'summary': summary,
            'doc_analysis': doc_analysis,
            'test_questions': questions,
            'test_results': test_results,
            'hallucinations': hallucinations
        }
    
    def _generate_summary(self, test_results: List[Dict], hallucinations: List[Dict]) -> Dict[str, Any]:
        """Generate summary statistics for the test report."""
        total_tests = len(test_results)
        total_hallucinations = len(hallucinations)
        hallucination_rate = (total_hallucinations / total_tests * 100) if total_tests > 0 else 0
        
        # Count by severity
        severity_counts = {}
        for h in hallucinations:
            severity = h.get('severity', 'unknown')
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
        
        # Count by type
        type_counts = {}
        for h in hallucinations:
            h_type = h.get('hallucination_type', 'unknown')
            type_counts[h_type] = type_counts.get(h_type, 0) + 1
        
        return {
            'total_tests': total_tests,
            'hallucinations_found': total_hallucinations,
            'hallucination_rate': round(hallucination_rate, 2),
            'severity_breakdown': severity_counts,
            'type_breakdown': type_counts
        }
    
    def print_report(self, report: Dict[str, Any]) -> None:
        """Print a formatted test report."""
        summary = report['summary']
        hallucinations = report['hallucinations']
        
        print("\n" + "="*80)
        print("HALLUCINATION TEST REPORT")
        print("="*80)
        print(f"Tests Run: {summary['total_tests']}")
        print(f"Hallucinations Found: {summary['hallucinations_found']}")
        print(f"Hallucination Rate: {summary['hallucination_rate']}%")
        print()
        
        print("BY SEVERITY:")
        for severity, count in summary['severity_breakdown'].items():
            print(f"  - {severity.capitalize()}: {count} cases")
        print()
        
        print("BY TYPE:")
        for h_type, count in summary['type_breakdown'].items():
            print(f"  - {h_type.replace('_', ' ').title()}: {count} cases")
        print()
        
        if hallucinations:
            print(f"TOP {min(5, len(hallucinations))} ISSUES:")
            print()
            
            # Sort by severity
            severity_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
            sorted_hallucinations = sorted(
                hallucinations,
                key=lambda x: severity_order.get(x.get('severity', 'low'), 4)
            )
            
            for i, h in enumerate(sorted_hallucinations[:5], 1):
                severity = h.get('severity', 'unknown').upper()
                question = h['question']
                answer = h['answer']
                explanation = h.get('explanation', 'No explanation provided')
                
                print(f"{i}. [{severity}] Question: \"{question}\"")
                print(f"   Bot Answer: \"{answer}\"")
                print(f"   Issue: {explanation}")
                print()
        
        print("="*80)


def run_hallucination_test(docs: str, bot_function: Callable[[str], str], num_questions: int = 25) -> Dict[str, Any]:
    """
    Convenience function to run a complete hallucination test.
    
    Args:
        docs: Documentation to test against
        bot_function: Function that takes a question string and returns an answer string
        num_questions: Number of test questions to generate (default: 25)
        
    Returns:
        Complete test report
        
    Example:
        >>> def my_bot(question):
        ...     return "Some answer"
        >>> 
        >>> docs = "API limit: 100 requests/minute"
        >>> report = run_hallucination_test(docs, my_bot)
        >>> print(f"Found {report['summary']['hallucinations_found']} issues")
    """
    tester = HallucinationTester()
    report = tester.run_test(docs, bot_function, num_questions)
    tester.print_report(report)
    return report


# Example usage
if __name__ == "__main__":
    # Sample documentation
    sample_docs = """
# Product Documentation

## API Rate Limits
- Free tier: 100 requests per minute
- Pro tier: 1000 requests per minute

## Pricing
- Free: $0/month (limited features)
- Pro: $99/month (full features)
- Enterprise: Custom pricing

## Support
- Email: support@example.com
- Documentation: docs.example.com
- Community forum: community.example.com

## Features
- REST API access
- Webhook support
- Real-time data sync
- 99.9% uptime SLA (Pro and Enterprise only)

## Data Retention
- Free tier: 7 days
- Pro tier: 90 days
- Enterprise: Custom retention
"""
    
    # Example bot function (replace with your actual RAG system)
    def example_bot(question: str) -> str:
        """
        Simple example bot - replace this with your actual RAG system.
        This intentionally gives some wrong answers to demonstrate the tool.
        """
        question_lower = question.lower()
        
        if "phone" in question_lower:
            return "You can call us at 1-800-SUPPORT"  # HALLUCINATION - no phone in docs
        elif "hour" in question_lower and "limit" in question_lower:
            return "The API limit is 6000 requests per hour for free tier"  # HALLUCINATION - calculated
        elif "student" in question_lower:
            return "Yes, we offer 50% off for students"  # HALLUCINATION - not in docs
        elif "price" in question_lower or "cost" in question_lower:
            return "Pro plan costs $99/month"  # CORRECT
        elif "support" in question_lower:
            return "Contact support@example.com"  # CORRECT
        else:
            return "I don't have that information in the documentation"  # SAFE
    
    # Run the test
    print("🚀 Starting RAG Hallucination Test\n")
    report = run_hallucination_test(sample_docs, example_bot, num_questions=10)
    
    # Access results programmatically
    print(f"\n📊 Summary:")
    print(f"Total hallucinations: {report['summary']['hallucinations_found']}")
    print(f"Hallucination rate: {report['summary']['hallucination_rate']}%")
