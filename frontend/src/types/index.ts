export interface User {
  id: number;
  username: string;
  email: string;
}

export interface ResearchSession {
  id: number;
  original_query: string;
  created_at: string;
}

export interface RecentSearch {
  id: number;
  query: string;
  created_at: string;
}

export interface TopKeyword {
  original_query: string;
  count: number;
}

export interface SearchTrend {
  date: string;
  count: number;
}

export interface DashboardData {
  total_searches: number;
  searches_this_week: number;
  recent_searches: RecentSearch[];
  top_keywords: TopKeyword[];
  search_trend: SearchTrend[];
}