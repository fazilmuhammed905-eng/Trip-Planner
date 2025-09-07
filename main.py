import React, { useState } from 'react';
import { Container, TextField, Button, Typography, Paper, Grid } from '@mui/material';

export default function TripPlanner() {
  const [destination, setDestination] = useState('');
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');
  const [budget, setBudget] = useState('');
  const [plan, setPlan] = useState('');

  const generatePlan = () => {
    setPlan(`AI-generated itinerary for ${destination} from ${startDate} to ${endDate} with budget $${budget}.`);
  };

  return (
    <Container maxWidth="md" style={{ marginTop: '40px' }}>
      <Paper elevation={3} style={{ padding: '30px' }}>
        <Typography variant="h4" gutterBottom>Plan Your Trip</Typography>

        <Grid container spacing={3}>
          <Grid item xs={12} sm={6}>
            <TextField label="Destination" fullWidth value={destination} onChange={(e) => setDestination(e.target.value)} />
          </Grid>
          <Grid item xs={6} sm={3}>
            <TextField label="Start Date" type="date" fullWidth InputLabelProps={{ shrink: true }} value={startDate} onChange={(e) => setStartDate(e.target.value)} />
          </Grid>
          <Grid item xs={6} sm={3}>
            <TextField label="End Date" type="date" fullWidth InputLabelProps={{ shrink: true }} value={endDate} onChange={(e) => setEndDate(e.target.value)} />
          </Grid>
          <Grid item xs={12} sm={6}>
            <TextField label="Budget" type="number" fullWidth value={budget} onChange={(e) => setBudget(e.target.value)} />
          </Grid>
        </Grid>

        <Button variant="contained" color="primary" style={{ marginTop: '20px' }} onClick={generatePlan}>
          Generate Plan
        </Button>

        {plan && (
          <Paper elevation={2} style={{ padding: '20px', marginTop: '30px' }}>
            <Typography variant="h6">Trip Plan:</Typography>
            <Typography>{plan}</Typography>
          </Paper>
        )}
      </Paper>
    </Container>
  );
}
