import type { Curriculum } from "./types";

export async function fetchCurriculum(
  search: string,
  category: string,
  signal?: AbortSignal,
): Promise<Curriculum> {
  const params = new URLSearchParams();
  if (search.trim()) params.set("search", search.trim());
  if (category !== "all") params.set("category", category);

  const query = params.size > 0 ? `?${params.toString()}` : "";
  const response = await fetch(`/api/v1/curriculum${query}`, { signal });
  if (!response.ok) {
    throw new Error(`Curriculum request failed (${response.status}). Please try again.`);
  }
  return (await response.json()) as Curriculum;
}
