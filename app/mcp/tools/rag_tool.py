from app.services.vector import search_docs

def search_kb(args):
    return search_docs(args["query"])