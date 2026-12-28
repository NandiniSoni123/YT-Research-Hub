import { useEffect, useState } from "react";
import AppLayout from "../components/AppLayout";
import { getSearches, deleteSearch, type SearchItem } from "../services/researchService";

const History = () => {
  const [searches, setSearches] = useState<SearchItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [hasNextPage, setHasNextPage] = useState(false);
  const [hasPreviousPage, setHasPreviousPage] = useState(false);

  const fetchSearches = async (requestedPage = page) => {
    setLoading(true);
    try {
      const data = await getSearches(requestedPage);
      setSearches(data.results);
      setHasNextPage(Boolean(data.next));
      setHasPreviousPage(Boolean(data.previous));
      setPage(requestedPage);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchSearches(1);
  }, []);

  const handleDelete = async (id: number) => {
    try {
      await deleteSearch(id);
      await fetchSearches(page);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <AppLayout title="Search history">
      <div className="recent-card">
        {loading ? (
          <p className="empty-text">Loading...</p>
        ) : searches.length === 0 ? (
          <p className="empty-text">No searches yet.</p>
        ) : (
          searches.map((item) => (
            <div className="history-row" key={item.id}>
              <div>
                <p style={{ margin: 0, color: "#FFFFFF", fontSize: "13px" }}>
                  <i className="ti ti-search" style={{ marginRight: "9px", color: "#5F5E5A" }} />
                  {item.keyword}
                </p>
                <p style={{ margin: "2px 0 0 23px", color: "#5F5E5A", fontSize: "11px" }}>
                  {new Date(item.created_at).toLocaleString()}
                </p>
              </div>
              <i
                className="ti ti-trash"
                style={{ color: "#5F5E5A", cursor: "pointer", fontSize: "16px" }}
                onClick={() => handleDelete(item.id)}
              />
            </div>
          ))
        )}
      </div>

      {!loading && (hasPreviousPage || hasNextPage) && (
        <div style={{ display: "flex", justifyContent: "flex-end", gap: "8px", marginTop: "16px" }}>
          <button
            type="button"
            className="research-btn"
            disabled={!hasPreviousPage}
            onClick={() => fetchSearches(page - 1)}
          >
            Previous
          </button>
          <button
            type="button"
            className="research-btn"
            disabled={!hasNextPage}
            onClick={() => fetchSearches(page + 1)}
          >
            Next
          </button>
        </div>
      )}
    </AppLayout>
  );
};

export default History;
