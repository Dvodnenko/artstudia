import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import router from './App.jsx'
import { RouterProvider } from 'react-router-dom'

createRoot(document.getElementById('root')).render(
<<<<<<< HEAD
  <StrictMode>
    <App />
  </StrictMode>,
=======
	// <StrictMode>
	<RouterProvider router={router} />
	// {/* </StrictMode> */}
>>>>>>> aaaa3ac (Mister business Branch (#5))
)
