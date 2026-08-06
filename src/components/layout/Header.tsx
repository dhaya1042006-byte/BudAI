import logo from "../../assets/logo.png";

function Header() {
  return (
    <header className="header">
      <div className="header-left">
        <img
          src={logo}
          alt="BudAI Logo"
          className="header-logo"
        />

        <h2>BudAI</h2>
      </div>
    </header>
  );
}

export default Header;