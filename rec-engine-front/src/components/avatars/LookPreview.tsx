// src/components/avatars/LookPreview.tsx
import React, { FC } from 'react';

interface LookPreviewProps {
  avatarId: string;
}

const LookPreview: FC<LookPreviewProps> = ({ avatarId }) => (
  <div className="mt-4">
    <h3 className="text-lg font-semibold mb-2">Aperçu visuel</h3>
    <img
      src={`/avatar/${avatarId}/preview/look.png`}
      alt="Aperçu du clone visuel"
      className="w-full max-w-md rounded-md border"
    />
  </div>
);

export default LookPreview;
