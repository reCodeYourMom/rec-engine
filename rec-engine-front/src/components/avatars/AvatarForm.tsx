// File: src/components/avatars/AvatarForm.tsx
'use client';
import React, { useState, useEffect, ChangeEvent, FormEvent } from 'react';
import Container from '@/components/ui/Container';
import Input from '@/components/ui/Input';
import Button from '@/components/ui/Button';
import VideoUpload from '@/components/avatars/VideoUpload';
import CloneStatus from '@/components/avatars/CloneStatus';
import LookPreview from '@/components/avatars/LookPreview';
import AudioPreview from '@/components/avatars/AudioPreview';
import { postAvatar, getAvatarStatus } from '@/utils/fetcher';

const AvatarForm: React.FC = () => {
  const [name, setName] = useState<string>('');
  const [description, setDescription] = useState<string>('');
  const [videoFile, setVideoFile] = useState<File | null>(null);
  const [avatarId, setAvatarId] = useState<string | null>(null);
  const [isUploading, setUploading] = useState<boolean>(false);
  const [isProcessing, setProcessing] = useState<boolean>(false);
  const [isDone, setDone] = useState<boolean>(false);

  useEffect(() => {
    let interval: number;
    if (avatarId && isProcessing) {
      interval = window.setInterval(async () => {
        try {
          const { clone, looks, voices } = await getAvatarStatus(avatarId);
          if (clone && looks && voices) {
            setProcessing(false);
            setDone(true);
            clearInterval(interval);
          }
        } catch (e) {
          console.error(e);
        }
      }, 3000);
    }
    return () => clearInterval(interval);
  }, [avatarId, isProcessing]);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!videoFile) return;

    setUploading(true);
    const formData = new FormData();
    formData.append('name', name);
    formData.append('description', description);
    formData.append('video', videoFile);

    try {
      const { avatar_id } = await postAvatar(formData);
      setUploading(false);
      setProcessing(true);
      setAvatarId(avatar_id);
    } catch (error) {
      console.error(error);
      setUploading(false);
    }
  };

  return (
    <Container className='py-8'>
      {!avatarId && (
        <form onSubmit={handleSubmit} className="space-y-6 bg-background p-6 rounded-standard shadow-sm">
          <Input
            label="Nom de l'avatar"
            value={name}
            onChange={(e: ChangeEvent<HTMLInputElement>) => setName(e.target.value)}
            placeholder="Entrez un nom"
          />

          <Input
            label="Description"
            multiline
            value={description}
            onChange={(e: ChangeEvent<HTMLTextAreaElement>) => setDescription(e.target.value)}
            placeholder="Brève description"
          />

          <VideoUpload onFileSelect={setVideoFile} disabled={isUploading} />

          <Button type="submit" disabled={!videoFile || isUploading}>
            Create clone
          </Button>
        </form>
      )}

      {avatarId && (
        <div className="mt-8 space-y-6">
          <CloneStatus
            isUploading={isUploading}
            isProcessing={isProcessing}
            isDone={isDone}
          />

          {isDone && (
            <div className='grid grid-cols-1 md:grid-cols-2 gap-6'>
              <LookPreview avatarId={avatarId} />
              <AudioPreview avatarId={avatarId} />
            </div>
          )}
        </div>
      )}
    </Container>
  );
};

export default AvatarForm;

