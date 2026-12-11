from parsr_client.parsr_output_interpreter import ParsrOutputInterpreter


SAMPLE_DOC = {
    'pages': [
        {
            'pageNumber': 1,
            'elements': [
                {
                    'type': 'paragraph',
                    'content': [
                        {
                            'type': 'line',
                            'content': [
                                {'type': 'word', 'content': 'Hello'},
                                {'type': 'word', 'content': 'world'},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            'pageNumber': 2,
            'elements': [
                {
                    'type': 'heading',
                    'content': [
                        {
                            'type': 'line',
                            'content': [
                                {'type': 'word', 'content': 'Second'},
                                {'type': 'word', 'content': 'page'},
                            ],
                        }
                    ],
                }
            ],
        },
    ]
}


def test_get_text_all_pages():
    interpreter = ParsrOutputInterpreter(SAMPLE_DOC)
    assert interpreter.get_text() == 'Hello world \n\nSecond page \n\n'


def test_get_text_single_page():
    interpreter = ParsrOutputInterpreter(SAMPLE_DOC)
    assert interpreter.get_text(page_number=1) == 'Hello world \n\n'
    assert interpreter.get_text(page_number=2) == 'Second page \n\n'
