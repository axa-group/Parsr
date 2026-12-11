from unittest.mock import MagicMock, patch

from parsr_client.parsr_client import ParsrClient


def test_send_document_with_explicit_server(tmp_path):
    pdf_file = tmp_path / 'sample.pdf'
    config_file = tmp_path / 'config.json'
    pdf_file.write_bytes(b'%PDF-1.4\n')
    config_file.write_text('{}')

    mock_response = MagicMock(status_code=202, text='job-123')
    client = ParsrClient(server='', revision_history={})

    with patch('parsr_client.parsr_client.post', return_value=mock_response) as mock_post:
        result = client.send_document(
            file_path=str(pdf_file),
            config_path=str(config_file),
            server='custom-host:3001',
        )

    mock_post.assert_called_once()
    assert mock_post.call_args[0][0] == 'http://custom-host:3001/api/v1/document'
    assert result['status_code'] == 202
    assert result['server_response'] == 'job-123'


def test_send_documents_folder_with_explicit_server(tmp_path, monkeypatch):
    docs_dir = tmp_path / 'docs'
    docs_dir.mkdir()
    (docs_dir / 'a.pdf').write_bytes(b'%PDF-1.4\n')
    config_file = tmp_path / 'config.json'
    config_file.write_text('{}')

    mock_response = MagicMock(status_code=202, text='job-456')
    client = ParsrClient(server='', revision_history={})
    monkeypatch.chdir(tmp_path)

    with patch('parsr_client.parsr_client.post', return_value=mock_response) as mock_post:
        responses = client.send_documents_folder(
            folder=str(docs_dir),
            config=str(config_file),
            server='custom-host:3001',
        )

    mock_post.assert_called_once()
    assert mock_post.call_args[0][0] == 'http://custom-host:3001/api/v1/document'
    assert len(responses) == 1
    assert responses[0]['server_response'] == 'job-456'


def test_get_status_with_explicit_server():
    mock_response = MagicMock(text='{"status": "done"}')
    client = ParsrClient(server='', revision_history={})

    with patch('parsr_client.parsr_client.get', return_value=mock_response) as mock_get:
        result = client.get_status(request_id='job-789', server='custom-host:3001')

    mock_get.assert_called_once_with('http://custom-host:3001/api/v1/queue/job-789')
    assert result == {'request_id': 'job-789', 'server_response': {'status': 'done'}}
