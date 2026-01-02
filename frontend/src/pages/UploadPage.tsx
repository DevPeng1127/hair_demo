import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { uploadImage, consultStyle, getStyles, composeImage } from '../api/client';
import { ImageUploader } from '../components/ImageUploader';
import { BeforeAfterView } from '../components/BeforeAfterView';
import './UploadPage.css';

interface Style {
    style_id: string;
    name_ko: string;
    description: string;
    compose_prompt: string;
}

interface Consultation {
    recommended_style_id: string;
    recommended_style_name: string; // Added field
    consultation_text: string;
}

export const UploadPage: React.FC = () => {
    // Component State
    const [selectedFile, setSelectedFile] = useState<File | null>(null);
    const [imageId, setImageId] = useState<string | null>(null);
    const [resultId, setResultId] = useState<string | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [isLoading, setIsLoading] = useState(false);
    const [isGenerating, setIsGenerating] = useState(false);
    
    const [styles, setStyles] = useState<Style[]>([]);
    const [consultation, setConsultation] = useState<Consultation | null>(null);
    const [selectedStyleId, setSelectedStyleId] = useState<string | null>(null);
    const [isDemoMode, setIsDemoMode] = useState(false);

    // Fetch styles on component mount
    useEffect(() => {
        const fetchStyles = async () => {
            try {
                const response = await getStyles();
                setStyles(response.data);
            } catch (err) {
                setError('스타일을 불러올 수 없습니다.');
                console.error(err);
            }
        };
        fetchStyles();
    }, []);

    // Handlers
    const handleImageSelected = (file: File) => {
        setSelectedFile(file);
        setImageId(null);
        setConsultation(null);
        setSelectedStyleId(null);
        setResultId(null);
        setError(null);
    };

    const handleUpload = async () => {
        if (!selectedFile) {
            setError('먼저 이미지를 선택해주세요.');
            return;
        }
        setIsLoading(true);
        setError(null);
        try {
            const response = await uploadImage(selectedFile);
            setImageId(response.data.image_id);
        } catch (err) {
            setError('이미지 업로드에 실패했습니다. 다시 시도해주세요.');
            console.error(err);
        } finally {
            setIsLoading(false);
        }
    };
    
    const handleConsult = async () => {
        if (!imageId) {
            setError('먼저 이미지를 업로드해주세요.');
            return;
        }
        setIsLoading(true);
        setError(null);
        try {
            const response = await consultStyle(imageId);
            setConsultation(response.data);
            setSelectedStyleId(response.data.recommended_style_id);
            if (response.data.consultation_text.includes("AI is not configured")) {
                setIsDemoMode(true);
            }
        } catch (err) {
            setError('스타일 컨설팅에 실패했습니다. 다시 시도해주세요.');
            console.error(err);
        } finally {
            setIsLoading(false);
        }
    };

    const handleGenerate = async () => {
        if (!imageId || !selectedStyleId) {
            setError('이전 단계를 먼저 완료해주세요.');
            return;
        }
        setIsGenerating(true);
        setError(null);
        try {
            const response = await composeImage(imageId, selectedStyleId);
            setResultId(response.data.result_id);
        } catch (err) {
            setError('이미지 생성에 실패했습니다. 다시 시도해주세요.');
            console.error(err);
        } finally {
            setIsGenerating(false);
        }
    };

    // Derived State
    const originalImageUrl = imageId ? `http://localhost:8000/api/image/original/${imageId}` : '';
    const resultImageUrl = resultId ? `http://localhost:8000/api/image/result/${resultId}` : '';

    return (
        <div className="container">
            {isDemoMode && <div className="demo-notice"><strong>데모 모드:</strong> AI 기능이 설정되지 않았습니다. 기본 데이터를 사용합니다.</div>}
            {error && <p className="error-message">{error}</p>}
            
            {/* 1. Upload */}
            <div className="card">
                <h2>1. 이미지 업로드</h2>
                <ImageUploader onImageUpload={handleImageSelected} />
                <button onClick={handleUpload} disabled={!selectedFile || isLoading}>
                    {isLoading ? '업로드 중...' : '이미지 업로드'}
                </button>
            </div>

            {/* 2. Consult */}
            {imageId && (
                <div className="card">
                    <h2>2. AI 컨설팅</h2>
                    <img src={originalImageUrl} alt="Original" className="preview-image" />
                    <button onClick={handleConsult} disabled={isLoading || !!consultation}>
                        {isLoading ? '컨설팅 중...' : 'AI 컨설팅 요청'}
                    </button>
                </div>
            )}

            {/* 3. Select Style & Generate */}
            {consultation && (
                <div className="card">
                    <h2>3. 스타일 선택 및 생성</h2>
                    <div className="consultation-result">
                        <h3>추천 스타일: <span className="highlight">{consultation.recommended_style_name}</span></h3>
                        <div className="consultation-text">
                            <p>{consultation.consultation_text}</p>
                        </div>
                    </div>
                    
                    <div className="style-selector">
                        {styles.map(style => (
                            <div
                                key={style.style_id}
                                className={`style-card ${selectedStyleId === style.style_id ? 'selected' : ''} ${consultation.recommended_style_id === style.style_id ? 'recommended' : ''}`}
                                onClick={() => setSelectedStyleId(style.style_id)}
                            >
                                {style.name_ko}
                                {consultation.recommended_style_id === style.style_id && <span className="recommended-badge">AI Pick</span>}
                            </div>
                        ))}
                    </div>

                    <button onClick={handleGenerate} disabled={!selectedStyleId || isGenerating}>
                        {isGenerating ? '생성 중...' : '최종 이미지 생성'}
                    </button>
                </div>
            )}
            
            {/* 4. Result */}
            {resultId && (
                 <div className="card">
                    <h2>4. 최종 결과</h2>
                    <BeforeAfterView beforeUrl={originalImageUrl} afterUrl={resultImageUrl} />
                    <div className="share-link">
                         <Link to={`/result/${resultId}`}>이 결과 공유하기</Link>
                    </div>
                 </div>
            )}
        </div>
    );
};
