// File: src/components/avatars/VideoUpload.tsx
import React, { FC, ChangeEvent } from 'react';

interface VideoUploadProps {
  onFileSelect: (file: File) => void;
  disabled?: boolean;
}

const VideoUpload: FC<VideoUploadProps> = ({ onFileSelect, disabled = false }) => {
  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) onFileSelect(file);
  };

  return (
    <div>
      <label htmlFor="video" className="block mb-1 text-sm font-medium text-gray-700">
        Vidéo (HD ≥ 2 min)
      </label>
      <input
        id="video"
        type="file"
        accept="video/*"
        onChange={handleChange}
        disabled={disabled}
        className="block w-full text-sm text-gray-900 border border-gray-300 rounded-lg cursor-pointer bg-white focus:outline-none"
      />
    </div>
  );
};

export default VideoUpload;