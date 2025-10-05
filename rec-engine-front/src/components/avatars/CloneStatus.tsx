// File: src/components/avatars/CloneStatus.tsx
import React, { FC } from 'react';
import Spinner from '@/components/ui/Spinner';

interface CloneStatusProps {
  isUploading: boolean;
  isProcessing: boolean;
  isDone: boolean;
}

const CloneStatus: FC<CloneStatusProps> = ({ isUploading, isProcessing, isDone }) => (
  <div className="space-y-4">
    {isUploading && (
      <div className="flex items-center">
        <Spinner /> <span className="ml-2">Téléversement en cours...</span>
      </div>
    )}
    {isProcessing && (
      <div className="flex items-center">
        <Spinner /> <span className="ml-2">Traitement en cours...</span>
      </div>
    )}
    {isDone && <div className="text-green-600 font-semibold">Clone prêt !</div>}
  </div>
);

export default CloneStatus;