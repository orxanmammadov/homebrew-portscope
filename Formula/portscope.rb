class Portscope < Formula
  desc "Find processes listening on local TCP ports"
  homepage "https://github.com/orxanmammadov/portscope"
  version "0.2.0"
  license "MIT"

  on_macos do
    if Hardware::CPU.arm?
      url "https://github.com/orxanmammadov/portscope/releases/download/v0.2.0/portscope-macos-arm64.tar.gz"
      sha256 "68d849754123ca208bfd99370dc3656ee8bebfa20be316ba3f4dbbb90b92d8f3"
    else
      url "https://github.com/orxanmammadov/portscope/releases/download/v0.2.0/portscope-macos-x86_64.tar.gz"
      sha256 "326ff8ec1131677adfec0da35850abdaab5d8fe32a648728de9c6498be0e1371"
    end
  end

  on_linux do
    url "https://github.com/orxanmammadov/portscope/releases/download/v0.2.0/portscope-linux-x86_64.tar.gz"
    sha256 "b1c610c15282aa74ed2a827221eca3f3a2c531ab11d86c65826e7b7da1bcadeb"
    depends_on arch: :x86_64
  end

  def install
    bin.install "portscope"
  end

  test do
    assert_equal "portscope #{version}", shell_output("#{bin}/portscope --version").strip
    assert_match "Usage:", shell_output("#{bin}/portscope --help")
  end
end
