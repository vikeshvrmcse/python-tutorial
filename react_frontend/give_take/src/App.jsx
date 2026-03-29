import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [message, setMessage] = useState('');

  const sendData = async () => {
    try {
      const response = await axios.post('http://localhost:8000/', {
        name: 'John Doe',
        age: 30
      });
      setMessage(response.data.message);
      console.log(response.data);
    } catch (error) {
      console.error('Error sending data:', error);
    }
  };

  return (
    <div style={{display:'flex', flexDirection:'column', justifyContent:'center',justifyItems:'center', alignItems:'center'}}>
      <h1>Send Data to Django</h1>
      <button onClick={sendData}>Send Data</button>
      <p>{message}</p>
    </div>
  );
}

export default App;
