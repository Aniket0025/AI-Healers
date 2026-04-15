def get_retriever(db, tenant_id, version=None):

    def filter_fn(meta):
        if version:
            return meta["tenant_id"] == tenant_id and meta["version"] == version
        return meta["tenant_id"] == tenant_id

    return db.as_retriever(
        search_kwargs={
            "k": 5,
            "filter": filter_fn
        }
    )