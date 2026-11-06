#!/usr/bin/env python3
"""Deterministic loopback-only Ollama transport for documentation UI captures.

Exercises the real Mini-A UI without using a paid model or private data.
This is a fixture, not evidence of model quality or real provider cost.
"""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ANSWER = """## Release checklist

- Review the documentation for clear, complete instructions.
- Check installation in a clean environment.
- Publish only after the examples pass.

The notes make passing examples a condition of publication.
"""


class Handler(BaseHTTPRequestHandler):
    last_check = {}
    def log_message(self, *_):
        pass

    def send_json(self, value):
        body = json.dumps(value).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/docs-checks':
            self.send_json(Handler.last_check)
        elif self.path == '/api/tags':
            self.send_json({'models': [{'name': 'docs-demo', 'model': 'docs-demo'}]})
        else:
            self.send_json({'version': 'documentation-fixture'})

    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
        if self.path == '/api/show':
            self.send_json({'capabilities': ['completion', 'tools'], 'model_info': {'llama.context_length': 65536}})
            return
        text = '\n'.join(str(m.get('content', '')) for m in request.get('messages', []))
        Handler.last_check = {
            'sample_notes_in_request': 'The documentation is ready for review.' in text
                and 'Publish only after the examples pass.' in text,
            'message_count': len(request.get('messages', []))
        }
        answer = ('A Markdown file is a plain text document that uses simple symbols for headings, lists, and other formatting.'
                  if 'what a Markdown file is' in text else ANSWER)
        content = json.dumps({'thought': 'Return the supplied demonstration answer.', 'action': 'final', 'answer': answer})
        response = {'model': 'docs-demo', 'created_at': '2026-11-05T12:00:00Z',
                    'message': {'role': 'assistant', 'content': content}, 'response': content,
                    'done': True, 'done_reason': 'stop', 'prompt_eval_count': 120, 'eval_count': 70,
                    'total_duration': 1000000000, 'eval_duration': 500000000}
        if request.get('stream'):
            body = (json.dumps(response) + '\n').encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/x-ndjson')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_json(response)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=18789)
    args = parser.parse_args()
    server = ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
    print(f'Documentation fixture listening on 127.0.0.1:{args.port}', flush=True)
    server.serve_forever()
