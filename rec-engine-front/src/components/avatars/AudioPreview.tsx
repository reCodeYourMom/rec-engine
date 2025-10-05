// src/components/avatars/AudioPreview.tsx
import React, { FC } from 'react';

interface AudioPreviewProps {
  avatarId: string;
}

const AudioPreview: FC<AudioPreviewProps> = ({ avatarId }) => (
  <div className="mt-4">
    <h3 className="text-lg font-semibold mb-2">Aperçu audio</h3>
    <audio
      src={`/avatar/${avatarId}/preview/audio.mp3`}
      controls
      className="w-full"
    />
  </div>
);

export default AudioPreview;
