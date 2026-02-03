fetch("/plan")
  .then(res => res.json())
  .then(data => {
    document.getElementById("plan").innerText =
      JSON.stringify(data, null, 2);
  });
