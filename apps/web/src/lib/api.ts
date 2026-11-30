const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export function getApiUrl(path: string): URL {
  return new URL(
    path.replace(/^\/+/, ""),
    `${API_BASE_URL.replace(/\/+$/, "")}/`,
  );
}
