import axios from "axios";

const API = axios.create({
  baseURL: "/school/api", // use correct prefix for backend endpoints
});

export const fetchTeam = async () => {
  const res = await API.get("teams/");
  return res.data;
};
