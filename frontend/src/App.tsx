import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { UploadPage } from './pages/UploadPage';
import { ResultPage } from './pages/ResultPage';
import './App.css';

function App() {
    return (
        <Router>
            <div className="App">
                <header className="App-header">
                    <Link to="/" style={{ textDecoration: 'none', color: 'inherit' }}>
                        <h1>헤어 컨설팅 AI</h1>
                    </Link>
                </header>
                <main>
                    <Routes>
                        <Route path="/" element={<UploadPage />} />
                        <Route path="/result/:resultId" element={<ResultPage />} />
                    </Routes>
                </main>
            </div>
        </Router>
    );
}

export default App;
