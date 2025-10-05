import { NextApiRequest, NextApiResponse } from "next";

// Désactivé bodyParser pour multipart/form-data
export const config = { api: { bodyParser: false } };

export default function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== "POST") {
    res.setHeader("Allow", ["POST"]);
    return res.status(405).end(`Method ${req.method} Not Allowed`);
  }
  // Stub de réponse : renvoie un avatar_id
  return res.status(200).json({ avatar_id: "mock-123" });
}
