import api from "./api";
// import type { DashboardData } from "../types";

// export const getDashboard = async (): Promise<DashboardData> => {
//   const response = await api.get("/dashboard/");
//   return response.data;
// };
export const getDashboard = async () => {
  const response = await api.get("/dashboard/stats/");
  return response.data;
};