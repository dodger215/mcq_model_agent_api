import './App.css'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import FileUploadForm from './pages/upload';
import TestPage from './pages/TestPage';
import 'bootstrap/dist/css/bootstrap.min.css';

function App() {


  return (
    <>
      <Router>
        <Routes>
          <Route path='/' element={<FileUploadForm/>}/>
          <Route path='/test' element={<TestPage/>} />
        </Routes>
      </Router>
      
    </>
  )
}

export default App
