const express = require('express');
const axios = require('axios');

const app = express();
const PORT = 9876;
const WINDOW_SIZE = 10;

let numberWindow = [];

app.get('/numbers/:id', async (req, res) => {
  const id = req.params.id;

  if (!['p', 'f', 'e', 'r'].includes(id)) {
    return res.status(400).json({ error: 'Invalid number ID' });
  }

  const url = `http://20.244.56.144/test/${id}`;
  let responseData = [];

  try {
    const response = await axios.get(url, { timeout: 2000 });
    responseData = response.data.numbers || [];
  } catch (err) {
    if (err.code === 'ECONNABORTED') {
      return res.status(504).json({ error: 'Timeout while fetching numbers' });
    }
    return res.status(500).json({ error: 'Failed to fetch numbers' });
  }

  const windowPrevState = [...numberWindow];

  for (const num of responseData) {
    if (!numberWindow.includes(num)) {
      numberWindow.push(num);
      if (numberWindow.length > WINDOW_SIZE) {
        numberWindow.shift();
      }
    }
  }

  const average = numberWindow.length === 0 ? 0 :
    numberWindow.reduce((acc, val) => acc + val, 0) / numberWindow.length;

  res.json({
    windowPrevState,
    windowCurrState: numberWindow,
    numbers: responseData,
    avg: parseFloat(average.toFixed(2))
  });
});

app.listen(PORT, () => {
  console.log(`✅ Server is running on http://localhost:${PORT}`);
});