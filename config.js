// API Configuration
// Change this to your deployed backend URL when deploying
const API_BASE_URL = window.location.hostname === 'localhost' 
  ? 'http://localhost:4001' 
  : window.location.origin;

export { API_BASE_URL };
