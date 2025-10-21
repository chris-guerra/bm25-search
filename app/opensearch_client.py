from opensearchpy import OpenSearch

from app.config import settings


def get_opensearch_client() -> OpenSearch:
    """Create and return OpenSearch client."""
    auth = None
    if settings.opensearch_username and settings.opensearch_password:
        auth = (settings.opensearch_username, settings.opensearch_password)
    
    client = OpenSearch(
        hosts=[settings.opensearch_url],
        http_auth=auth,
        use_ssl=False,
        verify_certs=False,
        ssl_assert_hostname=False,
        ssl_show_warn=False,
    )
    
    return client
