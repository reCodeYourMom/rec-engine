// src/utils/fetcher.ts
export const fetcher = async (url: string, options?: RequestInit) => {
  const res = await fetch(url, options);
  if (!res.ok) {
    const error = await res.text();
    throw new Error(error || 'Erreur API');
  }
  return res.json();
};

export const postAvatar = (formData: FormData) =>
  fetcher("/api/avatar", { method: "POST", body: formData });

export const getAvatarStatus = (id: string) =>
  fetcher(`/api/avatar/${id}`, { method: "GET" });
