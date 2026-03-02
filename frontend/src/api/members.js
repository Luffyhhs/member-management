import { api } from "./client";

export const fetchMembers = (params) =>
  api.get("/members/", { params }).then((res) => res.data);

export const fetchMember = (id) =>
  api.get(`/members/${id}/`).then((res) => res.data);

export const createMember = (data) =>
  api.post("/members/", data).then((res) => res.data);

export const updateMember = (id, data) =>
  api.patch(`/members/${id}/`, data).then((res) => res.data);

export const deactivateMember = (id) =>
  api.delete(`/members/${id}/`);
