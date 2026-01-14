"""
Flask backend API for RAG Hallucination Tester Web Interface
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from hallucination_tester import HallucinationTester
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize tester
tester = HallucinationTester()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'message': 'RAG Hallucination Tester API is running'})

@app.route('/api/parse-docs', methods=['POST'])
def parse_docs():
    """Parse documentation and extract structured information."""
    try:
        data = request.json
        docs = data.get('documentation', '')
        
        if not docs:
            return jsonify({'error': 'Documentation is required'}), 400
        
        analysis = tester.parse_documentation(docs)
        return jsonify({'success': True, 'analysis': analysis})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/generate-questions', methods=['POST'])
def generate_questions():
    """Generate adversarial test questions."""
    try:
        data = request.json
        docs = data.get('documentation', '')
        num_questions = data.get('num_questions', 25)
        
        if not docs:
            return jsonify({'error': 'Documentation is required'}), 400
        
        # Parse docs first
        doc_analysis = tester.parse_documentation(docs)
        
        # Generate questions
        questions = tester.generate_adversarial_questions(docs, doc_analysis, num_questions)
        
        return jsonify({
            'success': True,
            'questions': questions,
            'doc_analysis': doc_analysis
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/test-answer', methods=['POST'])
def test_answer():
    """Test a single bot answer for hallucination."""
    try:
        data = request.json
        docs = data.get('documentation', '')
        question = data.get('question', '')
        answer = data.get('answer', '')
        
        if not all([docs, question, answer]):
            return jsonify({'error': 'Documentation, question, and answer are required'}), 400
        
        detection = tester.detect_hallucination(docs, question, answer)
        
        return jsonify({'success': True, 'detection': detection})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/run-full-test', methods=['POST'])
def run_full_test():
    """Run a complete hallucination test (requires bot endpoint)."""
    try:
        data = request.json
        docs = data.get('documentation', '')
        bot_url = data.get('bot_url', '')
        num_questions = data.get('num_questions', 25)
        test_answers = data.get('test_answers', [])  # Pre-generated answers
        
        if not docs:
            return jsonify({'error': 'Documentation is required'}), 400
        
        # Parse documentation
        doc_analysis = tester.parse_documentation(docs)
        
        # Generate questions
        questions = tester.generate_adversarial_questions(docs, doc_analysis, num_questions)
        
        # If test_answers provided, use them; otherwise return questions for frontend to test
        if test_answers:
            # Run hallucination detection on provided answers
            test_results = []
            hallucinations = []
            
            for i, item in enumerate(test_answers):
                question = item.get('question', '')
                answer = item.get('answer', '')
                
                result = {
                    'question': question,
                    'answer': answer,
                    'question_type': item.get('question_type', 'unknown')
                }
                test_results.append(result)
                
                # Detect hallucination
                detection = tester.detect_hallucination(docs, question, answer)
                
                if detection.get('is_hallucination'):
                    hallucinations.append({**result, **detection})
            
            # Generate summary
            summary = tester._generate_summary(test_results, hallucinations)
            
            return jsonify({
                'success': True,
                'report': {
                    'summary': summary,
                    'doc_analysis': doc_analysis,
                    'test_questions': questions,
                    'test_results': test_results,
                    'hallucinations': hallucinations
                }
            })
        else:
            # Just return questions for frontend to test against bot
            return jsonify({
                'success': True,
                'questions': questions,
                'doc_analysis': doc_analysis
            })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
