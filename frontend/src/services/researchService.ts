import api from "./api";

export interface SearchItem {
  id: number;
  keyword: string;
  created_at: string;
}

export interface PaginatedSearches {
  count: number;
  next: string | null;
  previous: string | null;
  results: SearchItem[];
}

export interface VideoResultItem {
  video_id: string;
  title: string;
  description: string;
  channel_title: string;
  published_at: string;
  thumbnail_url?: string;
  view_count?: number;
  like_count?: number;
  comment_count?: number;
  duration?: string;
  relevance_score?: number;
}

export interface ResearchAnalytics {
  total_videos: number;
  average_relevance_score: number;
  average_views: number;
  average_likes: number;
  average_comments: number;
  average_engagement: number;
  highest_rated_video?: {
    title: string;
    score: number;
  };
  most_viewed_video?: {
    title: string;
    views: number;
  };
}

export interface ResearchResponse {
  session_id: number;
  topic: string;
  analytics: ResearchAnalytics;
  results: VideoResultItem[];
}

export const createSearch = async (keyword: string): Promise<SearchItem> => {
  const response = await api.post("/searches/", { keyword });
  return response.data;
};

export const performTopicResearch = async (topic: string): Promise<ResearchResponse> => {
  const response = await api.post("/research/", { topic });
  return response.data;
};

export const getSearches = async (page = 1): Promise<PaginatedSearches> => {
  const response = await api.get("/searches/", { params: { page } });
  return response.data;
};

export const deleteSearch = async (id: number): Promise<void> => {
  await api.delete(`/searches/${id}/`);
};
